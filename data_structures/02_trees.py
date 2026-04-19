"""
Trees Data Structures
=====================

Hierarchical data structures with parent-child relationships.
Binary trees are the most common type of tree structure.
"""

class TreeNode:
    """Node for binary tree."""
    
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
    
    def __str__(self):
        return f"TreeNode({self.value})"

class BinarySearchTree:
    """Binary Search Tree implementation."""
    
    def __init__(self):
        self.root = None
    
    def insert(self, value):
        """Insert value into BST."""
        if self.root is None:
            self.root = TreeNode(value)
            print(f"Inserted root: {value}")
        else:
            self._insert_recursive(self.root, value)
    
    def _insert_recursive(self, node, value):
        """Helper method for recursive insertion."""
        if value < node.value:
            if node.left is None:
                node.left = TreeNode(value)
                print(f"Inserted {value} as left child of {node.value}")
            else:
                self._insert_recursive(node.left, value)
        elif value > node.value:
            if node.right is None:
                node.right = TreeNode(value)
                print(f"Inserted {value} as right child of {node.value}")
            else:
                self._insert_recursive(node.right, value)
    
    def search(self, value):
        """Search for value in BST."""
        return self._search_recursive(self.root, value)
    
    def _search_recursive(self, node, value):
        """Helper method for recursive search."""
        if node is None:
            return False
        if value == node.value:
            return True
        elif value < node.value:
            return self._search_recursive(node.left, value)
        else:
            return self._search_recursive(node.right, value)
    
    def inorder_traversal(self):
        """Inorder traversal (left, root, right)."""
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node, result):
        """Helper for inorder traversal."""
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.value)
            self._inorder_recursive(node.right, result)

# Real-world example: File system tree
class FileNode:
    """Node representing a file or directory."""
    
    def __init__(self, name, is_directory=False):
        self.name = name
        self.is_directory = is_directory
        self.children = []
    
    def add_child(self, child):
        """Add child node."""
        self.children.append(child)
    
    def display(self, level=0):
        """Display tree structure."""
        indent = "  " * level
        prefix = "📁" if self.is_directory else "📄"
        print(f"{indent}{prefix} {self.name}")
        for child in self.children:
            child.display(level + 1)

def bst_demo():
    """Demonstrate binary search tree."""
    print("=== Binary Search Tree Demo ===")
    bst = BinarySearchTree()
    
    # Insert values
    values = [50, 30, 70, 20, 40, 60, 80]
    for value in values:
        bst.insert(value)
    
    # Search for values
    print(f"Search 40: {bst.search(40)}")
    print(f"Search 99: {bst.search(99)}")
    
    # Show sorted order
    print(f"Inorder traversal: {bst.inorder_traversal()}")

def file_system_demo():
    """Demonstrate file system tree."""
    print("\n=== File System Tree Demo ===")
    root = FileNode("root", True)
    
    # Add directories and files
    documents = FileNode("Documents", True)
    documents.add_child(FileNode("resume.pdf"))
    documents.add_child(FileNode("report.docx"))
    
    pictures = FileNode("Pictures", True)
    pictures.add_child(FileNode("vacation.jpg"))
    pictures.add_child(FileNode("family.png"))
    
    root.add_child(documents)
    root.add_child(pictures)
    root.add_child(FileNode("readme.txt"))
    
    root.display()

if __name__ == "__main__":
    bst_demo()
    file_system_demo()
