from pathlib import Path
put = "img/level/mouving cubes/elevator"
folder = Path(put)

files = sorted(
    [f for f in folder.iterdir() if f.is_file()],
    key=lambda x: x.name
)

temp_files = []

for i, file in enumerate(files):
    temp_name = folder / f"__temp__{i+1}{file.suffix}"
    file.rename(temp_name)
    temp_files.append(temp_name)

for i, file in enumerate(temp_files):
    new_name = folder / f"{i+1:02d}{file.suffix.lower()}"
    file.rename(new_name)