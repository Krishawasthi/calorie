"""
Train the food classifier on Food-101 using transfer learning.

This version downloads Food-101 directly from the official ETH Zurich source
and builds tf.data pipelines from the dataset's own train/test split. It does
NOT use tensorflow_datasets, which avoids the protobuf/Python-3.13 errors.

Two phases:
  1. Freeze the MobileNetV2 base, train only the new head (fast, stable).
  2. Unfreeze the top layers of the base and fine-tune at a low LR.

First run downloads ~5 GB and extracts ~100k images. Training is far faster
on a GPU; on CPU it will be slow.

Usage:
    python train.py
"""
import os
import ssl
import json
import tarfile
import urllib.request

import tensorflow as tf

from model import build_model, IMG_SIZE

# Use certifi's CA bundle so downloads work even when the system Python (e.g.
# python.org builds on macOS) has no configured certificates.
try:
    import certifi
    _SSL_CTX = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    _SSL_CTX = ssl.create_default_context()

DATA_URL = "http://data.vision.ee.ethz.ch/cvl/food-101.tar.gz"
BATCH_SIZE = 32
EPOCHS_HEAD = 5          # phase 1: train the head
EPOCHS_FINETUNE = 5      # phase 2: fine-tune top base layers
FINETUNE_LAYERS = 30     # how many of the base's top layers to unfreeze
AUTOTUNE = tf.data.AUTOTUNE


def _download_with_progress(url: str, dest: str):
    """Stream a download to `dest` using a certifi-backed SSL context."""
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, context=_SSL_CTX) as resp, open(dest, "wb") as out:
        total = int(resp.headers.get("Content-Length", 0))
        done = 0
        chunk = 1024 * 256
        while True:
            buf = resp.read(chunk)
            if not buf:
                break
            out.write(buf)
            done += len(buf)
            if total:
                pct = done / total * 100
                print(f"\r  {done/1e6:7.1f} MB / {total/1e6:.1f} MB ({pct:5.1f}%)",
                      end="", flush=True)
        print()


def download_food101(data_dir: str = "data") -> str:
    """
    Ensure Food-101 is available locally; return the path to the food-101 folder.

    Order of operations:
      1. If data/food-101/images already exists, use it.
      2. If data/food-101.tar.gz exists (e.g. you downloaded it manually), extract.
      3. Otherwise download it from the official source, then extract.
    """
    os.makedirs(data_dir, exist_ok=True)
    food_dir = os.path.join(data_dir, "food-101")
    archive = os.path.join(data_dir, "food-101.tar.gz")

    if os.path.isdir(os.path.join(food_dir, "images")):
        print("Food-101 already present.")
        return food_dir

    if not os.path.exists(archive):
        print("Downloading Food-101 (~5 GB). The host can be slow; please wait...")
        try:
            _download_with_progress(DATA_URL, archive)
        except Exception as e:  # noqa: BLE001
            if os.path.exists(archive):
                os.remove(archive)  # drop a partial file
            raise RuntimeError(
                f"Download failed: {e}\n\n"
                f"Workaround: download the file yourself (browser or curl) from\n"
                f"  {DATA_URL}\n"
                f"and save it as:\n  {os.path.abspath(archive)}\n"
                f"then re-run `python train.py` (it will skip the download)."
            ) from e

    print("Extracting Food-101 (a few minutes)...")
    with tarfile.open(archive, "r:gz") as tar:
        try:
            tar.extractall(data_dir, filter="data")   # Python 3.12+
        except TypeError:
            tar.extractall(data_dir)
    return food_dir


def load_split(food_dir: str, split: str):
    """Build (paths, labels, class_names) for split in {'train', 'test'}."""
    meta = os.path.join(food_dir, "meta")
    with open(os.path.join(meta, "classes.txt")) as f:
        class_names = [line.strip() for line in f if line.strip()]
    class_to_idx = {c: i for i, c in enumerate(class_names)}

    with open(os.path.join(meta, f"{split}.txt")) as f:
        rel_paths = [line.strip() for line in f if line.strip()]

    images_dir = os.path.join(food_dir, "images")
    paths = [os.path.join(images_dir, r + ".jpg") for r in rel_paths]
    labels = [class_to_idx[r.split("/")[0]] for r in rel_paths]
    return paths, labels, class_names


def make_dataset(paths, labels, training=False):
    ds = tf.data.Dataset.from_tensor_slices((paths, labels))
    if training:
        ds = ds.shuffle(len(paths), reshuffle_each_iteration=True)

    def _load(path, label):
        img = tf.io.read_file(path)
        img = tf.io.decode_jpeg(img, channels=3)          # force RGB
        img = tf.image.resize(img, (IMG_SIZE, IMG_SIZE))   # -> float32 [0, 255]
        return img, label

    ds = ds.map(_load, num_parallel_calls=AUTOTUNE)
    return ds.batch(BATCH_SIZE).prefetch(AUTOTUNE)


def main():
    print("Preparing Food-101...")
    food_dir = download_food101()

    train_paths, train_labels, class_names = load_split(food_dir, "train")
    test_paths, test_labels, _ = load_split(food_dir, "test")

    with open("class_names.json", "w") as f:
        json.dump(class_names, f, indent=2)
    print(f"{len(class_names)} classes. "
          f"{len(train_paths)} train / {len(test_paths)} test images. "
          f"Saved class_names.json")

    train_ds = make_dataset(train_paths, train_labels, training=True)
    val_ds = make_dataset(test_paths, test_labels)

    model, base = build_model()

    # ---- Phase 1: train the head ----
    model.compile(
        optimizer=tf.keras.optimizers.Adam(1e-3),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    print("\nPhase 1: training classification head...")
    model.fit(train_ds, validation_data=val_ds, epochs=EPOCHS_HEAD)

    # ---- Phase 2: fine-tune top base layers ----
    base.trainable = True
    for layer in base.layers[:-FINETUNE_LAYERS]:
        layer.trainable = False

    model.compile(
        optimizer=tf.keras.optimizers.Adam(1e-5),   # low LR for fine-tuning
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    print("\nPhase 2: fine-tuning top base layers...")
    model.fit(train_ds, validation_data=val_ds, epochs=EPOCHS_FINETUNE)

    model.save("food_model.keras")
    print("\nSaved trained model to food_model.keras")


if __name__ == "__main__":
    main()
