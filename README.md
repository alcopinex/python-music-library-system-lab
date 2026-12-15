# Music Library System

A Python `Song` class that stores songs and keeps totals about the whole library.

## Features

- Create a song with a name, artist and genre
- Count the total number of songs
- List all unique artists and genres
- Count the songs in each genre and by each artist

## Installation

```bash
pipenv install
pipenv shell
```

## Usage

Run this from inside the `lib` folder:

```python
from song import Song

Song("Halo", "Beyonce", "Pop")
Song("99 Problems", "Jay Z", "Rap")

print(Song.count)         # 2
print(Song.genres)        # ['Pop', 'Rap']
print(Song.artists)       # ['Beyonce', 'Jay Z']
print(Song.genre_count)   # {'Pop': 1, 'Rap': 1}
print(Song.artist_count)  # {'Beyonce': 1, 'Jay Z': 1}
```

## Testing

```bash
pytest
```

## Screenshot

![Passing tests](screenshot.png)