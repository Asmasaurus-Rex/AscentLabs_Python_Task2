import random

songs =[ "Kal ho na ho", "Fashion", "Tum hi ho", "Jolene", "Tujh mein rab dikhta hai", "Chop Chop Slide", "Duo", "Raabta", "Jeene laga hoon", "Fallen Down"]
playlist = []

try:
    with open("playlist.txt", "r") as file:
        for song in file:
            if song.strip():
                playlist.append(song.strip())
    print("Your previously saved playlist has been loaded!")
except FileNotFoundError:
    print("No previous playlist found. Starting a new one.")

print("Welcome to the music playlist generator!")
print("Here are some songs you can choose from:")
for i, song in enumerate(songs):
    print(f"{i + 1}. {song}")
    
def add_to_playlist():
    print("Please select songs by entering their numbers separated by commas (e.g., 1,3,5).")
    print("Type 'custom' to add your own song title.")

    while True:
        selected_songs = input("Your selection (or type 'done' to finish): ")

        if selected_songs.lower() == "done":
            break

        elif selected_songs.lower() == "custom":
            custom_song = input("Enter your song title: ").strip()
            if custom_song:
                playlist.append(custom_song)
                print(f"{custom_song} has been added!")
            else:
                print("Song title cannot be empty.")

        else:
            try:
                indices = [int(num.strip()) - 1 for num in selected_songs.split(",")]
                for index in indices:
                    if 0 <= index < len(songs):
                        playlist.append(songs[index])
                    else:
                        print(f"Invalid selection: {index + 1}. Please choose a number between 1 and {len(songs)}.")
            except ValueError:
                print("Invalid input. Please enter numbers separated by commas.")


def options():
    print("would you like to 1.Shuffle, 2.Sort(Alphabetically), 3.Find the longest song title, 4.Save or 5.Edit your playlist?(choose any one or quit): ")
    selection=input()

    if selection=="quit":
        return False

    elif selection=="1":
        random.shuffle(playlist)
        print("Your playlist has been shuffled!")
        for song in playlist:
            print(f"- {song}")

    elif selection=="2":
        playlist.sort()
        print("Your playlist has been sorted alphabetically!")
        for song in playlist:
            print(f"- {song}")

    elif selection=="3":
        if len(playlist) > 0:
            longest_song = max(playlist, key=len)
            print(f"The longest song title in your playlist is: {longest_song}")
        else:
            print("Your playlist is empty!")

    elif selection=="4":
        with open("playlist.txt", "w") as file:
            for song in playlist:
                file.write(f"{song}\n")
        print("Your playlist has been saved to 'playlist.txt'.")

    elif selection=="5":
        print("Editing your playlist...")
        print("Would you like to add or remove a song? (add/remove):")
        edit_choice=input()

        if edit_choice.lower()=="add":
            add_to_playlist()

        elif edit_choice.lower()=="remove":
            if len(playlist) == 0:
                print("Your playlist is empty!")
            else:
                print("Enter the numbers of the songs you want to remove, separated by commas (e.g., 1,3,5):")
                try:
                    remove_indices = [int(num.strip()) - 1 for num in input().split(",")]
                    for index in sorted(set(remove_indices), reverse=True):
                        if 0 <= index < len(playlist):
                            removed_song = playlist.pop(index)
                            print(f"{removed_song} has been removed from your playlist.")
                        else:
                            print(f"Invalid selection: {index + 1}. No song was removed.")
                except ValueError:
                    print("Invalid input. Please enter song numbers separated by commas.")


add_to_playlist()

print("Your playlist has been created! Here are the songs you selected:")
for song in playlist:
    print(f"- {song}")

while True:
    if options() == False:
        print("Thank you for using the playlist generator!")
        break
