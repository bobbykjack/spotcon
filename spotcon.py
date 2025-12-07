import spotipy
from spotipy.oauth2 import SpotifyOAuth


def init():
    return spotipy.Spotify(
        auth_manager=SpotifyOAuth(scope="user-library-read,user-top-read")
    )


def print_preamble():
    print("# Spotify Constricted")
    print("## Contents")
    print("\n- [Top artists](#top-artists)")
    print("    - [Short term](#short-term-4-weeks)")
    print("    - [Medium term](#medium-term-6-months)")
    print("    - [Long term](#long-term-1-year)")
    print("- [Top tracks](#top-tracks)")
    print("    - [Short term](#short-term-4-weeks-1)")
    print("    - [Medium term](#medium-term-6-months-1)")
    print("    - [Long term](#long-term-1-year-1)")
    print("- [Top genres](#top-genres)")


def get_artists(sp, time):
    return sp.current_user_top_artists(limit=50, time_range=time)


def get_tracks(sp, time):
    return sp.current_user_top_tracks(limit=50, time_range=time)


# Print artists in a list.
def print_artists(artists):
    for idx, item in enumerate(artists["items"]):
        imgurl = item["images"][0]["url"]
        url = item["external_urls"]["spotify"]
        print("1. ![](" + imgurl + ") [" + item["name"] + "](" + url + ")")


# Print tracks in a list.
def print_tracks(tracks):
    for idx, item in enumerate(tracks["items"]):
        imgurl = item["album"]["images"][0]["url"]
        url = item["external_urls"]["spotify"]
        print("1. ![](" + imgurl + ") [" + item["name"] + "](" + url + ")")


def print_genre_stats(artists):
    all_genres = {}

    for idx, item in enumerate(artists["items"]):
        for idx2, genre in enumerate(item["genres"]):
            if genre in all_genres:
                all_genres[genre] += 1
            else:
                all_genres[genre] = 1

    all_genres = sorted(all_genres.items(), key=lambda x: x[1], reverse=True)

    for i in range(10):
        print("- " + all_genres[i][0] + " (" + str(all_genres[i][1]) + ")")


sp = init()

print_preamble()


print("\n## Top artists")

print("\n### Short term (~4 weeks)")
print_artists(get_artists(sp, "short_term"))

print("\n### Medium term (~6 months)")
print_artists(get_artists(sp, "medium_term"))

print("\n### Long term (~1 year)")
long_term_artists = get_artists(sp, "long_term")
print_artists(long_term_artists)


print("\n## Top tracks")

print("\n### Short term (~4 weeks)")
print_tracks(get_tracks(sp, "short_term"))

print("\n### Medium term (~6 months)")
print_tracks(get_tracks(sp, "medium_term"))

print("\n### Long term (~1 year)")
print_tracks(get_tracks(sp, "long_term"))

print("\n## Top genres")
print_genre_stats(long_term_artists)
