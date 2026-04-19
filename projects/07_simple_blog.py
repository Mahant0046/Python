"""
Simple Blog Project
===================

A basic blog engine demonstrating data structures, file I/O,
and content management with Markdown support.
"""

import json
import os
from datetime import datetime
from pathlib import Path

class BlogPost:
    """Blog post class with metadata and content."""
    
    def __init__(self, title, content, author, tags=None):
        self.title = title
        self.content = content
        self.author = author
        self.tags = tags or []
        self.created_at = datetime.now().isoformat()
        self.updated_at = self.created_at
        self.published = False
        self.views = 0
        self.likes = 0
    
    def to_dict(self):
        """Convert post to dictionary for JSON storage."""
        return {
            'title': self.title,
            'content': self.content,
            'author': self.author,
            'tags': self.tags,
            'created_at': self.created_at,
            'updated_at': self.updated_at,
            'published': self.published,
            'views': self.views,
            'likes': self.likes
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create BlogPost from dictionary."""
        post = cls(data['title'], data['content'], data['author'], data.get('tags', []))
        post.created_at = data.get('created_at', datetime.now().isoformat())
        post.updated_at = data.get('updated_at', datetime.now().isoformat())
        post.published = data.get('published', False)
        post.views = data.get('views', 0)
        post.likes = data.get('likes', 0)
        return post
    
    def publish(self):
        """Publish the blog post."""
        self.published = True
        self.updated_at = datetime.now().isoformat()
    
    def unpublish(self):
        """Unpublish the blog post."""
        self.published = False
        self.updated_at = datetime.now().isoformat()
    
    def increment_views(self):
        """Increment view count."""
        self.views += 1
    
    def like(self):
        """Increment like count."""
        self.likes += 1
    
    def update_content(self, new_content):
        """Update post content."""
        self.content = new_content
        self.updated_at = datetime.now().isoformat()
    
    def add_tag(self, tag):
        """Add a tag to the post."""
        if tag not in self.tags:
            self.tags.append(tag)
    
    def remove_tag(self, tag):
        """Remove a tag from the post."""
        if tag in self.tags:
            self.tags.remove(tag)
    
    def get_summary(self, length=100):
        """Get a summary of the post content."""
        if len(self.content) <= length:
            return self.content
        return self.content[:length] + "..."

class SimpleBlog:
    """Simple blog engine with post management."""
    
    def __init__(self, blog_name="My Blog", filename="blog_posts.json"):
        self.blog_name = blog_name
        self.filename = filename
        self.posts = []
        self.load_posts()
    
    def load_posts(self):
        """Load posts from JSON file."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as file:
                    data = json.load(file)
                    self.posts = [BlogPost.from_dict(post) for post in data]
                print(f"Loaded {len(self.posts)} blog posts")
            except json.JSONDecodeError:
                print("Error: Invalid JSON format")
                self.posts = []
            except Exception as e:
                print(f"Error loading posts: {e}")
                self.posts = []
        else:
            print("No existing blog file found. Starting fresh.")
    
    def save_posts(self):
        """Save posts to JSON file."""
        try:
            data = [post.to_dict() for post in self.posts]
            with open(self.filename, 'w') as file:
                json.dump(data, file, indent=2)
            print(f"Saved {len(self.posts)} blog posts")
        except Exception as e:
            print(f"Error saving posts: {e}")
    
    def create_post(self, title, content, author, tags=None):
        """Create a new blog post."""
        post = BlogPost(title, content, author, tags)
        self.posts.append(post)
        self.save_posts()
        print(f"Created new post: {title}")
        return post
    
    def get_post(self, post_id):
        """Get a post by ID."""
        if 0 <= post_id < len(self.posts):
            post = self.posts[post_id]
            post.increment_views()
            return post
        return None
    
    def update_post(self, post_id, new_content=None, new_title=None):
        """Update an existing post."""
        if 0 <= post_id < len(self.posts):
            post = self.posts[post_id]
            if new_content:
                post.update_content(new_content)
            if new_title:
                post.title = new_title
            self.save_posts()
            print(f"Updated post: {post.title}")
            return True
        print(f"Post ID {post_id} not found")
        return False
    
    def delete_post(self, post_id):
        """Delete a blog post."""
        if 0 <= post_id < len(self.posts):
            deleted_title = self.posts[post_id].title
            del self.posts[post_id]
            self.save_posts()
            print(f"Deleted post: {deleted_title}")
            return True
        print(f"Post ID {post_id} not found")
        return False
    
    def publish_post(self, post_id):
        """Publish a blog post."""
        if 0 <= post_id < len(self.posts):
            self.posts[post_id].publish()
            self.save_posts()
            print(f"Published post: {self.posts[post_id].title}")
            return True
        print(f"Post ID {post_id} not found")
        return False
    
    def unpublish_post(self, post_id):
        """Unpublish a blog post."""
        if 0 <= post_id < len(self.posts):
            self.posts[post_id].unpublish()
            self.save_posts()
            print(f"Unpublished post: {self.posts[post_id].title}")
            return True
        print(f"Post ID {post_id} not found")
        return False
    
    def like_post(self, post_id):
        """Like a blog post."""
        if 0 <= post_id < len(self.posts):
            self.posts[post_id].like()
            self.save_posts()
            print(f"Liked post: {self.posts[post_id].title}")
            return True
        print(f"Post ID {post_id} not found")
        return False
    
    def get_published_posts(self):
        """Get all published posts."""
        return [post for post in self.posts if post.published]
    
    def get_draft_posts(self):
        """Get all draft posts."""
        return [post for post in self.posts if not post.published]
    
    def get_posts_by_author(self, author):
        """Get all posts by a specific author."""
        return [post for post in self.posts if post.author == author]
    
    def get_posts_by_tag(self, tag):
        """Get all posts with a specific tag."""
        return [post for post in self.posts if tag in post.tags]
    
    def search_posts(self, query):
        """Search posts by title or content."""
        query = query.lower()
        results = []
        
        for post in self.posts:
            if (query in post.title.lower() or 
                query in post.content.lower() or
                query in post.author.lower()):
                results.append(post)
        
        return results
    
    def get_popular_posts(self, limit=5):
        """Get most viewed posts."""
        sorted_posts = sorted(self.posts, key=lambda x: x.views, reverse=True)
        return sorted_posts[:limit]
    
    def get_recent_posts(self, limit=5):
        """Get most recent posts."""
        sorted_posts = sorted(self.posts, key=lambda x: x.created_at, reverse=True)
        return sorted_posts[:limit]
    
    def get_all_tags(self):
        """Get all unique tags."""
        tags = set()
        for post in self.posts:
            tags.update(post.tags)
        return sorted(list(tags))
    
    def display_post(self, post):
        """Display a blog post in formatted view."""
        print("\n" + "="*70)
        print(f"Title: {post.title}")
        print(f"Author: {post.author}")
        print(f"Date: {post.created_at[:10]}")
        print(f"Tags: {', '.join(post.tags) if post.tags else 'None'}")
        print(f"Views: {post.views} | Likes: {post.likes}")
        print(f"Status: {'Published' if post.published else 'Draft'}")
        print("="*70)
        print(post.content)
        print("="*70)
    
    def display_post_list(self, posts):
        """Display a list of posts in table format."""
        if not posts:
            print("No posts to display")
            return
        
        print("\n" + "="*70)
        print(f"{'ID':<4} {'Title':<30} {'Author':<15} {'Status':<10} {'Views':<6}")
        print("="*70)
        
        for i, post in enumerate(posts):
            title = post.title[:27] + "..." if len(post.title) > 30 else post.title
            status = "Published" if post.published else "Draft"
            print(f"{i:<4} {title:<30} {post.author:<15} {status:<10} {post.views:<6}")
        
        print("="*70)
    
    def get_statistics(self):
        """Get blog statistics."""
        total = len(self.posts)
        published = len(self.get_published_posts())
        drafts = len(self.get_draft_posts())
        total_views = sum(post.views for post in self.posts)
        total_likes = sum(post.likes for post in self.posts)
        authors = len(set(post.author for post in self.posts))
        tags = len(self.get_all_tags())
        
        return {
            'total': total,
            'published': published,
            'drafts': drafts,
            'total_views': total_views,
            'total_likes': total_likes,
            'authors': authors,
            'tags': tags
        }

class BlogCLI:
    """Command-line interface for the blog engine."""
    
    def __init__(self):
        self.blog = SimpleBlog()
        self.commands = {
            'create': self.create_post_command,
            'list': self.list_posts_command,
            'view': self.view_post_command,
            'edit': self.edit_post_command,
            'delete': self.delete_post_command,
            'publish': self.publish_command,
            'unpublish': self.unpublish_command,
            'like': self.like_command,
            'search': self.search_command,
            'tags': self.tags_command,
            'stats': self.stats_command,
            'popular': self.popular_command,
            'recent': self.recent_command,
            'help': self.help_command,
            'exit': self.exit_command
        }
    
    def create_post_command(self):
        """Create a new blog post."""
        print("\n--- Create New Post ---")
        title = input("Title: ").strip()
        if not title:
            print("Title is required")
            return
        
        content = input("Content: ").strip()
        if not content:
            print("Content is required")
            return
        
        author = input("Author: ").strip()
        if not author:
            print("Author is required")
            return
        
        tags_input = input("Tags (comma-separated) [optional]: ").strip()
        tags = [tag.strip() for tag in tags_input.split(',')] if tags_input else []
        
        post = self.blog.create_post(title, content, author, tags)
        
        publish = input("Publish now? (y/n) [n]: ").strip().lower()
        if publish == 'y':
            self.blog.publish_post(len(self.blog.posts) - 1)
    
    def list_posts_command(self):
        """List all blog posts."""
        print("\n--- List Posts ---")
        print("Filter (all/published/drafts):")
        filter_type = input("Filter [all]: ").strip().lower()
        
        if filter_type == 'published':
            posts = self.blog.get_published_posts()
        elif filter_type == 'drafts':
            posts = self.blog.get_draft_posts()
        else:
            posts = self.blog.posts
        
        self.blog.display_post_list(posts)
    
    def view_post_command(self):
        """View a specific blog post."""
        print("\n--- View Post ---")
        try:
            post_id = int(input("Post ID: ").strip())
            post = self.blog.get_post(post_id)
            if post:
                self.blog.display_post(post)
            else:
                print("Post not found")
        except ValueError:
            print("Invalid post ID")
    
    def edit_post_command(self):
        """Edit an existing post."""
        print("\n--- Edit Post ---")
        try:
            post_id = int(input("Post ID: ").strip())
            if not (0 <= post_id < len(self.blog.posts)):
                print("Post not found")
                return
            
            new_title = input("New title [press Enter to keep current]: ").strip()
            new_content = input("New content [press Enter to keep current]: ").strip()
            
            self.blog.update_post(post_id, new_content if new_content else None, 
                                 new_title if new_title else None)
        except ValueError:
            print("Invalid post ID")
    
    def delete_post_command(self):
        """Delete a blog post."""
        print("\n--- Delete Post ---")
        try:
            post_id = int(input("Post ID: ").strip())
            confirm = input("Are you sure? (y/n): ").strip().lower()
            if confirm == 'y':
                self.blog.delete_post(post_id)
        except ValueError:
            print("Invalid post ID")
    
    def publish_command(self):
        """Publish a blog post."""
        print("\n--- Publish Post ---")
        try:
            post_id = int(input("Post ID: ").strip())
            self.blog.publish_post(post_id)
        except ValueError:
            print("Invalid post ID")
    
    def unpublish_command(self):
        """Unpublish a blog post."""
        print("\n--- Unpublish Post ---")
        try:
            post_id = int(input("Post ID: ").strip())
            self.blog.unpublish_post(post_id)
        except ValueError:
            print("Invalid post ID")
    
    def like_command(self):
        """Like a blog post."""
        print("\n--- Like Post ---")
        try:
            post_id = int(input("Post ID: ").strip())
            self.blog.like_post(post_id)
        except ValueError:
            print("Invalid post ID")
    
    def search_command(self):
        """Search for posts."""
        print("\n--- Search Posts ---")
        query = input("Search query: ").strip()
        if query:
            results = self.blog.search_posts(query)
            if results:
                print(f"Found {len(results)} results")
                self.blog.display_post_list(results)
            else:
                print("No results found")
    
    def tags_command(self):
        """List all tags."""
        tags = self.blog.get_all_tags()
        if tags:
            print(f"\nAll tags: {', '.join(tags)}")
        else:
            print("No tags found")
    
    def stats_command(self):
        """Show blog statistics."""
        stats = self.blog.get_statistics()
        print(f"\n=== Blog Statistics ===")
        print(f"Total posts: {stats['total']}")
        print(f"Published: {stats['published']}")
        print(f"Drafts: {stats['drafts']}")
        print(f"Total views: {stats['total_views']}")
        print(f"Total likes: {stats['total_likes']}")
        print(f"Authors: {stats['authors']}")
        print(f"Tags: {stats['tags']}")
    
    def popular_command(self):
        """Show popular posts."""
        limit = input("Limit [5]: ").strip()
        limit = int(limit) if limit else 5
        
        posts = self.blog.get_popular_posts(limit)
        print(f"\n=== Top {limit} Popular Posts ===")
        self.blog.display_post_list(posts)
    
    def recent_command(self):
        """Show recent posts."""
        limit = input("Limit [5]: ").strip()
        limit = int(limit) if limit else 5
        
        posts = self.blog.get_recent_posts(limit)
        print(f"\n=== {limit} Most Recent Posts ===")
        self.blog.display_post_list(posts)
    
    def help_command(self):
        """Show help information."""
        print("\n=== Simple Blog Help ===")
        print("Available commands:")
        for cmd, desc in self.commands.items():
            if cmd != 'help':
                print(f"  {cmd:<10} - {desc.__doc__}")
        print("\nPost Management:")
        print("  create    - Create new post")
        print("  list      - List all posts")
        print("  view      - View specific post")
        print("  edit      - Edit existing post")
        print("  delete    - Delete post")
        print("\nPublishing:")
        print("  publish   - Publish post")
        print("  unpublish - Unpublish post")
        print("  like      - Like a post")
        print("\nUtilities:")
        print("  search    - Search posts")
        print("  tags      - List all tags")
        print("  stats     - Show statistics")
        print("  popular   - Show popular posts")
        print("  recent    - Show recent posts")
    
    def exit_command(self):
        """Exit the application."""
        print("\nGoodbye!")
        return True
    
    def run(self):
        """Run the blog application."""
        print(f"=== {self.blog.blog_name} ===")
        print("Type 'help' for available commands")
        
        while True:
            try:
                command = input("\nBlog> ").strip().lower()
                
                if command in self.commands:
                    should_exit = self.commands[command]()
                    if should_exit:
                        break
                else:
                    print(f"Unknown command: {command}")
                    print("Type 'help' for available commands")
            
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except EOFError:
                print("\n\nGoodbye!")
                break

if __name__ == "__main__":
    # Run blog demo
    print("=== Simple Blog Demo ===")
    blog = SimpleBlog("Tech Blog")
    
    # Create sample posts
    blog.create_post("Getting Started with Python", 
                    "Python is a versatile programming language that's great for beginners.",
                    "Alice", ["Python", "Programming", "Tutorial"])
    
    blog.create_post("Web Development with Flask",
                    "Flask is a lightweight web framework for Python.",
                    "Bob", ["Web", "Flask", "Python"])
    
    blog.create_post("Data Analysis with Pandas",
                    "Pandas is a powerful data manipulation library.",
                    "Charlie", ["Data", "Pandas", "Analysis"])
    
    # Publish some posts
    blog.publish_post(0)
    blog.publish_post(1)
    
    # Like some posts
    blog.like_post(0)
    blog.like_post(0)
    blog.like_post(1)
    
    # Display all posts
    print("\n--- All Posts ---")
    blog.display_post_list(blog.posts)
    
    # View a specific post
    print("\n--- View Post ---")
    blog.display_post(blog.posts[0])
    
    # Show statistics
    stats = blog.get_statistics()
    print(f"\n--- Blog Statistics ---")
    print(f"Total posts: {stats['total']}")
    print(f"Published: {stats['published']}")
    print(f"Drafts: {stats['drafts']}")
    print(f"Total views: {stats['total_views']}")
    print(f"Total likes: {stats['total_likes']}")
    
    # Show popular posts
    print("\n--- Popular Posts ---")
    popular = blog.get_popular_posts(3)
    blog.display_post_list(popular)
    
    # Show recent posts
    print("\n--- Recent Posts ---")
    recent = blog.get_recent_posts(3)
    blog.display_post_list(recent)
    
    # Search posts
    print("\n--- Search Results ---")
    results = blog.search_posts("python")
    print(f"Found {len(results)} posts matching 'python'")
    
    # Show all tags
    print(f"\n--- All Tags ---")
    tags = blog.get_all_tags()
    print(f"Tags: {', '.join(tags)}")
    
    # Clean up
    if os.path.exists(blog.filename):
        os.remove(blog.filename)
        print(f"\nCleaned up: {blog.filename}")
