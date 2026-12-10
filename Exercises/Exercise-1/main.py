import requests
import os
import zipfile as z

download_uris = [
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2018_Q4.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q1.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q2.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q3.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q4.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2020_Q1.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2220_Q1.zip",
]

DIRECTORY = "downloads"


def main():
    # your code here

    # Create the downloads directory if doesn't exist
    os.makedirs(DIRECTORY, exist_ok=True)

    # Loop through the download URIs and download, extract, and delete the ZIP files
    for url in download_uris:
        try:
            # Download the ZIP file
            res = requests.get(url, timeout=60)

            # Check if the request was successful
            if res.status_code == 200:

                # Get the original name of the ZIP file and create the file path
                original_name = url.split("/")[-1]
                file_path = os.path.join(DIRECTORY, original_name)
                with open(file_path, "wb") as f:
                    f.write(res.content)
                print(f"Downloaded: {original_name}")

                # Extract the ZIP file and delete it
                with z.ZipFile(file_path, "r") as zipped:
                    zipped.extractall(DIRECTORY)
                print(f"Extracted: {original_name}")

                os.remove(file_path)
                print(f"Deleted: {original_name}")

            else:
                # Handle unsuccessful requests
                print(f"Failed to download: {url} with status code {res.status_code}")

        except requests.RequestException as e:
            # Handle download errors (e.g., network issues, timeouts)
            print(f"Download error: {url} - {e}")

        except z.BadZipFile:
            # Handle invalid ZIP files
            print(f"Invalid ZIP file: {original_name}")

        print(f"Finished processing: {url}")

if __name__ == "__main__":
    main()
