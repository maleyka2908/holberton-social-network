posts_db = []

def create_post(name, content):
    post = {"name": name, "content": content}
    posts_db.append(post)

def get_posts():
    return posts_db
