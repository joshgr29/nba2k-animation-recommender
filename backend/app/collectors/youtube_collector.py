import os
import requests
import html
from dotenv import load_dotenv

url = "https://www.googleapis.com/youtube/v3/search"

load_dotenv()

api_key = os.getenv("YOUTUBE_API_KEY")

if not api_key:
    raise ValueError("YouTube API key not found")
else:
    print("YouTube API key loaded successfully")


def search_videos(query, max_results=5):
    parameters = {
        "q": query,
        "part": "snippet",
        "type": "video",
        "maxResults": max_results,
        "key": api_key
    }

    try:
        response = requests.get(url, params=parameters, timeout=15)
    except requests.exceptions.Timeout:
        raise RuntimeError("Request timeout") from None
    except requests.exceptions.ConnectionError:
        raise RuntimeError("Connection error") from None
        

    if response.status_code != 200:
        raise RuntimeError(f"Code HTTP: {response.status_code}")
    
    print(f"Code HTTP: {response.status_code}")

    data = response.json()

    videos = []

    for item in data["items"]:
        info = {
                "video_id": item["id"]["videoId"],
                "published_at": item["snippet"]["publishedAt"],
                "channel_id": item["snippet"]["channelId"],
                "title": html.unescape(item["snippet"]["title"]),
                "description": item["snippet"]["description"],
                "creator": item["snippet"]["channelTitle"],
                "url": f"https://www.youtube.com/watch?v={item['id']['videoId']}"
        }
        videos.append(info)

    return videos

if __name__ == "__main__":
    test = search_videos("NBA 2K27 best dribble styles", 3)
    print(test)