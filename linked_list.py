class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    def display(self):
        current = self.head
        while current:
            print(current.data, end=" \n---\n")
            current = current.next
        print("None")

    def remove_beginning(self):
        if self.head is None:
            return None
        removed_data = self.head.data
        self.head = self.head.next
        return removed_data

    def remove_at_end(self):
        if self.head is None:
            return None
        if self.head.next is None:
            removed_data = self.head.data
            self.head = None
            return removed_data

        current = self.head
        while current.next.next:
            current = current.next
        removed_data = current.next.data
        current.next = None
        return removed_data

    def remove_at(self, data):
        if self.head is None:
            return None

        if self.head.data == data:
            removed_data = self.head.data
            self.head = self.head.next
            return removed_data

        current = self.head
        while current.next and current.next.data != data:
            current = current.next

        if current.next is None:
            return None

        removed_data = current.next.data
        current.next = current.next.next
        return removed_data


# Example usage
if __name__ == "__main__":
    ll = LinkedList()
    ll.insert_end(10)
    ll.insert_end(20)
    ll.insert_end(30)
    ll.insert_end(40)
    ll.display()

    print("Removed (beginning):", ll.remove_beginning())
    ll.display()

    print("Removed (end):", ll.remove_at_end())
    ll.display()

    print("Removed (specific 20):", ll.remove_at(20))
    ll.display()

    print("Removed (not found 99):", ll.remove_at(99))
