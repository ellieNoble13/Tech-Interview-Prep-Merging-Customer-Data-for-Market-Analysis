from arrayMerge import merge
import unittest

class TestMerge(unittest.TestCase):
    def test_merge1(self):
        customerData1 = [101, 104, 107, 0, 0, 0]
        m = 3
        customerData2 = [102, 105, 108]
        n = 3
        merge(customerData1, m, customerData2, m)
        self.assertEqual(customerData1, [101,102,104,105,107,108])

    def test_merge2(self):
        customerData1 = [103]
        m = 1
        customerData2 = []
        n = 0
        merge(customerData1, m, customerData2, n)
        self.assertEqual(customerData1, [103])

    #def test_merge3(self):
        #customerData1 = [999, 5, 2234, 0, 0, 0]
        #m = 3
        #customerData2 = [40004, 1]
        #n = 2
        #merge(customerData1, m, customerData2, n)
        #self.assertEqual(customerData1,  [1, 5, 999, 2234, 40004])
