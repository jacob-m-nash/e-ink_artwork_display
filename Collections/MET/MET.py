from Collections.collection import Collection
import requests
import os
import json
import csv


class MET(Collection):
    def load_collection(self):
        url = "https://media.githubusercontent.com/media/metmuseum/openaccess/refs/heads/master/MetObjects.csv"
        filename = url.split("/")[-1]
        filepath = f"Collections/MET/Data/{filename}"
        if os.path.isfile(filepath):
            print(f"File {filename} already found")
            return

        response = requests.get(url)
        if response.status_code != 200:
            # TODO: Log and throw
            raise
        with open(f"Collections/MET/Data/{filename}", "wb") as f:
            f.write(response.content)
        return

    def pre_filter_collection(self, filters):  # TODO: filter for missing images
        filename = "Collections/MET/Data/MetObjects.csv"
        pre_filtered = []
        with open(filename, encoding="utf-8-sig") as csvFile:
            csvReader = csv.reader(csvFile)
            fields = next(csvReader)
            for line in csvReader:
                zipped = dict(zip(fields, line))
                if (
                    "painting" not in zipped["Classification"].lower()
                    and "miscellaneous-paintings" in zipped["Classification"].lower()
                ):
                    continue

                pre_filtered.append(zipped)

            with open("Collections/MET/Data/pre_filtered.json", "w") as f:
                json.dump(pre_filtered, f, indent=2)
            return

    def get_image(self, image_url):
        return
