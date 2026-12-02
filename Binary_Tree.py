class BinaryTreeNode:
    def __init__(self,key):
        self.key = key
        self.left= None
        self.right=None

    def addChild(self,key):
        if key==self.key:
            return
        elif key<self.key:
            if self.left:
                self.left.addChild(key)
            else:
                self.left=BinaryTreeNode(key)
        else:
            if self.right:
                self.right.addChild(key)
            else:
                self.right=BinaryTreeNode(key)

    def inorderTraversal(self):
        inorderList=[]
        if self.left:
            inorderList+=self.left.inorderTraversal()
        inorderList.append(self.key)
        if self.right:
            inorderList += self.right.inorderTraversal()
        return inorderList

    def find_min(self):
        if self.left is None:
            return self.key
        return self.left.find_min()

    def deleteNode(self,val):
        if val<self.key:
            if self.left:
                self.left=self.left.deleteNode(val)
        elif val > self.key:
            if self.right:
                self.right = self.right.deleteNode(val)
        else:
            if self.left is None:
                return self.right
            elif self.right is None:
                return self.left
            min_val=self.right.find_min()
            self.key=min_val
            self.right=self.right.deleteNode(min_val)
            return self

    def height(self):
        if self is None:
            return 0
        left_height=self.left.height() if self.left else 0
        right_height=self.right.height() if self.right else 0
        return 1 + max(left_height,right_height)

    def is_balanced(self):
        if self is None:
            return 0
        left_heigth=self.left.height() if self.left else 0
        right_heigth=self.right.height() if self.right else 0
        if abs(left_heigth-right_heigth)>1:
            return False
        left_balanced=self.left.is_balanced() if self.left else True
        right_balanced=self.right.is_balanced() if self.right else True
        return left_balanced and right_balanced

def buildBinarySearchTree(values):
    root = BinaryTreeNode(values[0])
    for value in values[1:]:
        root.addChild(value)
    return root

if __name__=="__main__":
    values=[12,35,14,97,36,65,89]
    root=buildBinarySearchTree(values)
    print("Inorder traversal(initial tree) : ",root.inorderTraversal())
    roll_number_last_two_digits=25
    root.addChild(roll_number_last_two_digits)
    print("inorder traversal (after insertion): ",root.inorderTraversal())
    print("height of the BST : ",root.height())
    element_to_delete=35
    root.deleteNode(element_to_delete)
    print(f"in order traversal (after deleting{element_to_delete}) : ",root.inorderTraversal())
    print("Is the BST balanced? : ",root.is_balanced())