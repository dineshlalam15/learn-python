
class Node:
    def __init__(self, value=0, next=None):
        self.value = value 
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None
    
    def print_list(self):
        """Traversal of the linked list"""
        current = self.head
        while current: 
            print(current.value, end = " -> ")
            current = current.next
        print("None")
        
    def get_length(self):
        """Finding length of the linked list"""
        current = self.head
        len = 0
        while current: 
            len += 1
            current = current.next
        return len
    
    def insert_at_head(self, val: int):
        """Insert a node as the new head of the linked list"""
        new_node = Node(val)
        new_node.next = self.head
        self.head = new_node
    
    def insert_at_tail(self, val: int):
        """Inserting a new node as the tail of the linked list"""
        new_node = Node(val)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next: #Stops at the tail/last node
            current = current.next
        current.next = new_node
        
    def node_exists(self, val: int):
        """Check if a particular node exists in the linked list"""
        if self.head is None: 
            raise IndexError("Cannot operate empty linked list")
            return 
        current = self.head
        while current: 
            if current.value == val:
                return True
            current = current.next
        return False
    
    def find_pos(self, val:int):
        """Finding the position of a node in the linked list"""
        if self.head is None:
            raise IndexError("Cannot operate on empty linked list")
        current = self.head
        index = 0
        while current: 
            if current.value == val:
                return index
            index += 1
            current = current.next
        if index == 0:
            return -1 
        
    def delete_node(self, val: int):
        """Deleting a node in the linked list"""
        if self.head is None: 
            raise IndexError("Cannot operate on an empty linked list")
        if self.head.value == val: #If we need to delete head itself. 
            self.head = self.head.next
            return
        current = self.head
        while current.next: 
            if current.next.value == val: 
                current.next = current.next.next
            current = current.next

#Creating a linked list manually. 
if __name__ == "__main__":
    ll = LinkedList()
    ll.head = Node(1)
    ll.head.next = Node(2)
    ll.head.next.next = Node(3)
    ll.print_list()
    
    """
    Creating a linked list using a loop:
        1. Create a dummy node
        2. Assign the dummy_node to the current node. 
        3. Iterate the current_node and add values to the current node.
        4. Finally point the head of the linked list to the dummy_node.next
    """
    nums = [11,22,33,44,55,66]
    ll1 = LinkedList()
    dummy_node = Node(0)
    current = dummy_node
    for element in nums: 
        current.next = Node(element)
        current = current.next
    ll1.head = dummy_node.next
    ll1.print_list()



