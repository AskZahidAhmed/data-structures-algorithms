class BinarySearchTreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    # -------------------------
    # INSERT
    # -------------------------
    def add_child(self, data):
        if data == self.data:
            return

        if data < self.data:
            if self.left:
                self.left.add_child(data)
            else:
                self.left = BinarySearchTreeNode(data)
        else:
            if self.right:
                self.right.add_child(data)
            else:
                self.right = BinarySearchTreeNode(data)

    # -------------------------
    # SEARCH
    # -------------------------
    def search(self, val):
        if self.data == val:
            return True

        if val < self.data:
            if self.left:
                return self.left.search(val)
            return False
        else:
            if self.right:
                return self.right.search(val)
            return False

    # -------------------------
    # TRAVERSALS
    # -------------------------
    def in_order_traversal(self):
        elements = []

        if self.left:
            elements += self.left.in_order_traversal()

        elements.append(self.data)

        if self.right:
            elements += self.right.in_order_traversal()

        return elements

    def pre_order_traversal(self):
        elements = [self.data]

        if self.left:
            elements += self.left.pre_order_traversal()

        if self.right:
            elements += self.right.pre_order_traversal()

        return elements

    def post_order_traversal(self):
        elements = []

        if self.left:
            elements += self.left.post_order_traversal()

        if self.right:
            elements += self.right.post_order_traversal()

        elements.append(self.data)

        return elements

    # -------------------------
    # DELETE (ALL CASES)
    # -------------------------
    def delete(self, val):

        if val < self.data:
            if self.left:
                self.left = self.left.delete(val)

        elif val > self.data:
            if self.right:
                self.right = self.right.delete(val)

        else:
            # Case 1: No children
            if self.left is None and self.right is None:
                return None

            # Case 2: One child
            if self.left is None:
                return self.right

            if self.right is None:
                return self.left

            # Case 3: Two children
            min_val = self.right.find_min()
            self.data = min_val
            self.right = self.right.delete(min_val)

        return self

    # -------------------------
    # FIND MIN / MAX
    # -------------------------
    def find_min(self):
        if self.left is None:
            return self.data
        return self.left.find_min()

    def find_max(self):
        if self.right is None:
            return self.data
        return self.right.find_max()


# -------------------------
# BUILD TREE
# -------------------------
def build_tree(elements):
    if not elements:
        return None

    root = BinarySearchTreeNode(elements[0])

    for element in elements[1:]:
        root.add_child(element)

    return root


# -------------------------
# TESTING
# -------------------------
if __name__ == '__main__':

    numbers = [17, 4, 1, 20, 9, 23, 18, 34]

    numbers_tree = build_tree(numbers)

    print("In Order:", numbers_tree.in_order_traversal())
    print("Pre Order:", numbers_tree.pre_order_traversal())
    print("Post Order:", numbers_tree.post_order_traversal())

    # Delete 20 (node with one child)
    numbers_tree = build_tree(numbers)
    numbers_tree = numbers_tree.delete(20)
    print("After deleting 20:", numbers_tree.in_order_traversal())

    # Delete 9 (leaf node)
    numbers_tree = build_tree(numbers)
    numbers_tree = numbers_tree.delete(9)
    print("After deleting 9:", numbers_tree.in_order_traversal())

    # Delete 17 (root with two children)
    numbers_tree = build_tree(numbers)
    numbers_tree = numbers_tree.delete(17)
    print("After deleting 17:", numbers_tree.in_order_traversal())