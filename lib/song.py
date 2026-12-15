class Song:
    """A song in the music library.

    The class also keeps totals about all the songs created so far.
    """

    # Class attributes are shared by all songs
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artist_count = {}
    artists_count = {}

    def __init__(self, name, artist, genre):
        # Instance attributes belong to one song
        self.name = name
        self.artist = artist
        self.genre = genre

        # Update the library totals every time a song is created
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artists_count(artist)

    @classmethod
    def add_song_to_count(cls):
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        # Only add the genre if it is not in the list yet
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        # Only add the artist if they are not in the list yet
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        if genre in cls.genre_count:
            cls.genre_count[genre] += 1
        else:
            cls.genre_count[genre] = 1

    @classmethod
    def add_to_artists_count(cls, artist):
        if artist in cls.artist_count:
            cls.artist_count[artist] += 1
        else:
            cls.artist_count[artist] = 1

        # The tests use "artist_count" and the instructions say
        # "artists_count", so both names point to the same dictionary
        cls.artists_count = cls.artist_count