class MyHashMap(object):

    def __init__(self):
        self.hashmap = {}

    def put(self, key, value):
        """
        :type key: int
        :type value: int
        :rtype: None
        """
        self.hashmap[key] = value
        

    def get(self, key):
        """
        :type key: int
        :rtype: int
        """
        return self.hashmap.get(key, -1)

    def remove(self, key):
        """
        :type key: int
        :rtype: None
        """
        self.hashmap.pop(key,-1)