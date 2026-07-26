class HashTable:
    def __init__(self):
        self.collection = {}

    def hash(self,key):
        h = 0
        for i in key:
            h += ord(i)
        return h

    def add(self,key,value):
        h = self.hash(key)
        if h not in self.collection:
            self.collection[h] = {key:value}
        else:
            self.collection[h][key] = value
        return self.collection

    def remove(self,key):
        h = self.hash(key)
        if h not in self.collection:
            pass
        else:
            del self.collection[h][key]
        return self.collection

    def lookup(self,key):
        h = self.hash(key)
        if h not in self.collection:
            return None
        return self.collection[h][key]

hashTable = HashTable()
print(hashTable.hash('golf'))
print(hashTable.add('fcc','coding'))
print(hashTable.add('cfc','chemical'))
print(hashTable.lookup('fcc'))