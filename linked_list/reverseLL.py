from Linked_List import Node, LinkedList
from typing import Any


def reverseLL(head: Node) -> Node:
    length = find_length(head)
    for i in range(int(length/2)):
        node1 = get_node_at_index(head,i)
        node2 = get_node_at_index(head,length-i-1)
        swap_nodes(node1,node2)
    return head
        
def get_node_at_index(head: Node, index:int) -> Node:
    if head == None:
        raise IndexError("Cannot iterate an empty linked list")
    current = head
    for i in range(index):
        current = current.next
    return current
      
def find_length(head: Node) -> int:
    curr = head
    len = 0
    while curr:
        curr = curr.next
        len += 1
    return len

def swap_nodes(node1: Node, node2: Node) -> list[Node]:
    val1 = node1.value
    node1.value = node2.value
    node2.value = val1
    return [node1,node2]

def print_list(head: Node):
    current = head
    while current: 
        print(current.value, end=" -> ")
        current = current.next
    print("None")
        
def list_to_LinkedList(nums: list[Any])->Node:
    ll1 = LinkedList()
    dummy_node = Node(0)
    current = dummy_node
    for element in nums: 
        current.next = Node(element)
        current = current.next
    ll1.head = dummy_node.next
    return ll1.head

if __name__ == "__main__":
    nums = [9,18,27,36,45]
    test_head_node = list_to_LinkedList(nums)
    print_list(test_head_node)
    reverse_head_node = reverseLL(test_head_node)
    print_list(reverse_head_node)
