from pymongo import MongoClient
import sys
from bson import ObjectId

try:
    client = MongoClient("mongodb+srv://username:password@cluster0.hu6ks03.mongodb.net/", tlsAllowInvalidCertificates=True)
except Exception as e:
    print(f"Error connecting to MongoDB: {e}")
    sys.exit(1)

db = client["youtube_manager"]
collection = db["videos"]

def list_all_videos():
    videos = collection.find()
    print("\n")
    print("*" * 70)
    for video in videos:
        print(f"{video['_id']}. {video['name']} - {video['time']}")
    print("\n")
    print("*" * 70)

def add_video():
    name = input("Enter video name: ")
    time = input("Enter video time: ")
    collection.insert_one({"name": name, "time": time})
    print(f"Video {name} added successfully")

def update_video():
    list_all_videos()
    video_id = input("Enter the ID of the video to update: ")
    name = input("Enter new video name: ")
    time = input("Enter new video time: ")
    
    try:
        result = collection.update_one({"_id": ObjectId(video_id)}, {"$set": {"name": name, "time": time}})
        if result.modified_count > 0:
            print(f"Video {name} updated successfully")
        else:
            print("Video not found or no changes made")
    except Exception as e:
        print(f"Error updating video: {e}")

def delete_video():
    list_all_videos()
    video_id = input("Enter the ID of the video to delete: ")

    try:
        result = collection.delete_one({"_id": ObjectId(video_id)})
        if result.deleted_count > 0:
            print(f"Video {video_id} deleted successfully")
        else:
            print("Video not found")
    except Exception as e:
        print(f"Error deleting video: {e}")

def exit_application():
    print("Exiting the application...")
    sys.exit()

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
                exit_application()
            case _:
                print("Invalid choice selected")

if __name__ == "__main__":
    main()