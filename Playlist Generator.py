import random

songs =[ "Kal ho na ho", "Fashion", "Tum hi ho", "Jolene", "Tujh mein rab dikhta hai", "Chop Chop Slide", "Duo", "Raabta", "Jeene laga hoon", "Fallen Down"]
playlist = []
print("Welcome to the music playlist generator!")
print("Here are some songs you can choose from:")
for i, song in enumerate(songs):
    print(f"{i + 1}. {song}")
print("Please select songs by entering their numbers separated by commas (e.g., 1,3,5):")
while True:
    selected_songs = input("Your selection (or type 'done' to finish): ")
    if selected_songs.lower() == "done":
        break
    try:
        indices = [int(num.strip()) - 1 for num in selected_songs.split(",")]
        for index in indices:
            if 0 <= index < len(songs):
                playlist.append(songs[index])
            else:
                print(f"Invalid selection: {index + 1}. Please choose a number between 1 and {len(songs)}.")
    except ValueError:
        print("Invalid input. Please enter numbers separated by commas.")
print("Your playlist has been created! Here are the songs you selected:")
for song in playlist:
    print(f"- {song}")
    
print("Would you like to shuffle your playlist? (yes/no): ")
shuffle_playlist = input()
if shuffle_playlist.lower() == "yes":
    random.shuffle(playlist)
    print("Your playlist has been shuffled!")
    for song in playlist:
        print(f"- {song}")
sort_playlist = input("Would you like to sort your playlist alphabetically? (yes/no): ")
if sort_playlist.lower() == "yes":
    playlist.sort()
    print("Your playlist has been sorted alphabetically!")
    for song in playlist:
        print(f"- {song}")
print("The song with the longest title is:")
longest_song = max(playlist, key=len)
print(f"- {longest_song}")
print("Do you wish to save your playlist? (yes/no): ")
save_playlist = input()
if save_playlist.lower() == "yes":
    with open("playlist.txt", "w") as file:
        for song in playlist:
            file.write(f"{song}\n")
    print("Your playlist has been saved to 'playlist.txt'.")
