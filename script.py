import kagglehub

# Download latest version
path = kagglehub.dataset_download("gzdekzlkaya/movie-dataset-with-ids-and-genre-tags")

print("Path to dataset files:", path)