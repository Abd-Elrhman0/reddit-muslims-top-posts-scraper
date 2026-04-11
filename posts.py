import requests
import pandas as pd

# URL for the top posts in the "muslims" subreddit
url = "https://www.reddit.com/r/muslims/top/.json?t=all&limit=25"

# Reddit requires a User-Agent header to return JSON data
headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:147.0) Gecko/20100101 Firefox/147.0'
}


# Check if the request was successful
try:
    # Send a GET request to the Reddit API
    response = requests.get(url, headers=headers)

except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")
    exit(1)

# Convert the response to JSON
json_data = response.json()

# Extract the list of posts
posts = json_data['data']['children']

# Initialize a list to store post data
post_list = []

# Use enumerate to assign rank numbers to posts
for post in posts:
    # Create a dictionary for each post
    post_info = {
        'Rank': posts.index(post) + 1,  # Post position in the top list
        'Title': post['data']['title'],
        'Author': post['data']['author'],
        'Ups': post['data']['ups'],  # Upvotes
        'Downs': post['data']['downs'],  # Downvotes
        'Num_comments': post['data']['num_comments'],  # Number of comments
        'Url': post['data']['url'],  # Direct link to the post
    }
    # Append the dictionary to the list
    post_list.append(post_info)

# Convert the list of dictionaries into a pandas DataFrame
posts_data = pd.DataFrame(post_list)

# Save the DataFrame to a CSV file
posts_data.to_csv('Top_25_posts_in_muslims_subreddit.csv', index=False)