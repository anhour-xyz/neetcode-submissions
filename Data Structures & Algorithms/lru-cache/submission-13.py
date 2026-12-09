class Node:
    def __init__(self,key,val):
        self.key, self.val = key, val
        self.next = self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.map = {}
        self.left, self.right = Node(0,0), Node(0,0)
        self.left.next, self.right.prev = self.right, self.left
    
    def remove(self,node):
        pre, nxt = node.prev, node.next
        pre.next, nxt.prev = nxt, pre

    def insert(self,node):
        pre, nxt = self.right.prev, self.right
        pre.next = nxt.prev = node
        node.next, node.prev = nxt, pre

    def get(self, key: int) -> int:
        if key in self.map:
            self.remove(self.map[key])
            self.insert(self.map[key])
            return self.map[key].val
        return -1

    def put(self, key: int, value: int) -> None:
        
        if key in self.map:
            self.remove(self.map[key])
        self.map[key] = Node(key,value)
        self.insert(self.map[key])

        if len(self.map) > self.cap:
            lru = self.left.next
            self.remove(lru)
            del self.map[lru.key]
