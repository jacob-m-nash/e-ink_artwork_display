import os

import requests

import json
import pandas as pd
from Collections.collection import Collection


class NationalGalleryOfArt(Collection):
    def download_file(self, url):
        filename = url.split("/")[-1]
        filepath = f"Collections/NationalGalleryOfArt/Data/{filename}"
        if os.path.isfile(filepath):
            print(f"File {filename} already found")
            return
        response = requests.get(url)
        if response.status_code != 200:
            # TODO: Log and throw
            raise
        with open(filepath, "wb") as f:
            f.write(response.content)

        return

    def load_collection(self):
        objects_url = "https://raw.githubusercontent.com/NationalGalleryOfArt/opendata/refs/heads/main/data/objects.csv"
        self.download_file(objects_url)
        published_images_url = "https://raw.githubusercontent.com/NationalGalleryOfArt/opendata/refs/heads/main/data/published_images.csv"
        self.download_file(published_images_url)

    def pre_filter_collection(self, filters):
        filters = ["Drawing", "Print", "Painting"]
        published_images = pd.read_csv(
            "Collections/NationalGalleryOfArt/Data/published_images.csv"
        )
        objects = pd.read_csv("Collections/NationalGalleryOfArt/Data/objects.csv")
        merged = objects.merge(
            published_images,
            left_on="objectid",
            right_on="depictstmsobjectid",
            how="inner",
        )
        merged["image_url"] = merged["iiifurl"] + "/full/full/0/default.jpg"
        filtered = merged[merged["classification"].isin(filters)]
        filtered.to_json(
            "Collections/NationalGalleryOfArt/Data/pre_filtered.json",
            orient="records",
            indent=2,
        )
        return

    def get_image(self):
        return
