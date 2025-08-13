import sqlite3

conn = sqlite3.connect("youtube_videos_sqlite.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS videos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    time TEXT NOT NULL
)
""")

def list_all_videos():
    cursor.execute("SELECT * FROM videos")
    videos = cursor.fetchall()
    print("\n")
    print("*" * 70)
    for video in videos:
        print(f"{video[0]}. {video[1]} - {video[2]}")
    print("\n")
    print("*" * 70)

def add_video():
    name = input("Enter video name: ")
    time = input("Enter video time: ")
    cursor.execute("INSERT INTO videos (name, time) VALUES (?, ?)", (name, time))
    conn.commit()
    print(f"Video {name} added successfully")

def update_video():
    list_all_videos()
    index = int(input("Enter the index of the video to update: "))
    name = input("Enter new video name: ")
    time = input("Enter new video time: ")
    cursor.execute("UPDATE videos SET name = ?, time = ? WHERE id = ?", (name, time, index))
    conn.commit()
    print(f"Video {name} updated successfully")

def delete_video():
    list_all_videos()
    index = int(input("Enter the index of the video to delete: "))
    cursor.execute("DELETE FROM videos WHERE id = ?", (index,))
    conn.commit()
    print(f"Video {index} deleted successfully")

def main():
    while True:
        print("\n Youtube Manager | Choose an option ")
        print("1. List all youtube videos")
        print("2. Add a youtube video")
        print("3. Update a youtube video details")
        print("4. Delete a youtube video")
        print("5. Exit the application")

        choice = input("Enter your choice: ")
        match choice:
            case "1":
                list_all_videos()
            case "2":
                add_video()
            case "3":
                update_video()
            case "4":
                delete_video()
            case "5":
                break
            case _:
                print("Invalid choice selected")
    conn.close()

if __name__ == "__main__":
    main()