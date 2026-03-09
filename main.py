from ctypes import cdll


class CDLLNode:
    prev = None
    next = None
    payload = 0
    visited = False
    def __init__(self, num):
        self.payload = num

    def __eq__(self, other):
        if other is None:
            return False
        if self.visited and other.visited:
            self.visited = False
            other.visited = False
            return True
        if self.visited or other.visited:
            self.visited = False
            other.visited = False
            return False
        self.visited = True
        other.visited = True
        next_val = self.next==other.next
        self.visited = False
        other.visited = False
        return next_val



class CDLL:
    head:CDLLNode = None
    def insert(self, newNode :CDLLNode):
        if newNode is None:
            raise Exception("Inserting None node")
        if self.head is None:
            newNode.next = newNode
            newNode.prev = newNode
        else:
            newNode.next = self.head
            newNode.prev = self.head.prev
        self.head = newNode

    def delete(self, node :CDLLNode):
        if node is None:
            raise Exception("Deleting None node")
        if node.next == node:
            self.head = None
            return
        node.next.prev = node.prev
        node.prev.next = node.next
        if self.head == node:
            self.head = node.next

    def splice(self, list2:CDLL):
        if list2.head is None:
            return
        if self.head is None:
            self.head = list2.head
            list2.head = None
            return
        self.head.prev.next = list2.head
        list2.head.prev.next = self.head
        last_node = list2.head.prev
        list2.head.prev = self.head.prev
        self.head.prev = last_node
        list2.head = None



def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press ⌘F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
