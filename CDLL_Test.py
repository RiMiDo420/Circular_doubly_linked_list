import unittest

from main import CDLL, CDLLNode


class MyTestCase(unittest.TestCase):
    def test_insert_empty(self):
        test_list = CDLL()
        expected = CDLLNode(5)
        expected.next = expected
        expected.prev = expected

        test_list.insert(CDLLNode(5))

        self.assertEqual(test_list.head, expected)

    def test_insert(self):
        test_list = CDLL()
        expected1 = CDLLNode(5)
        expected2 = CDLLNode(8)
        expected3 = CDLLNode(9)
        expected4 = CDLLNode(1)
        expected4.next = expected3
        expected3.next = expected2
        expected2.next = expected1
        expected1.next = expected4
        expected1.prev = expected2
        expected2.prev = expected3
        expected3.prev = expected4
        expected4.prev = expected1

        expected = expected4


        test_list.insert(CDLLNode(5))
        test_list.insert(CDLLNode(8))
        test_list.insert(CDLLNode(9))
        test_list.insert(CDLLNode(1))

        self.assertEqual(test_list.head, expected)

    def test_delete(self):
        test_list = CDLL()

        build1 = CDLLNode(5)
        build2 = CDLLNode(8)
        build3 = CDLLNode(9)
        build4 = CDLLNode(1)
        build4.next = build3
        build3.next = build2
        build2.next = build1
        build1.next = build4
        build1.prev = build2
        build2.prev = build3
        build3.prev = build4
        build4.prev = build1

        hd = build4

        expected1 = CDLLNode(5)
        expected3 = CDLLNode(9)
        expected4 = CDLLNode(1)
        expected4.next = expected3
        expected3.next = expected1
        expected1.next = expected4
        expected1.prev = expected3
        expected3.prev = expected4
        expected4.prev = expected1

        expected = expected4

        test_list.head = hd

        test_list.delete(build2)

        self.assertEqual(test_list.head, expected)

    def test_delete_front(self):
        test_list = CDLL()

        build1 = CDLLNode(5)
        build2 = CDLLNode(8)
        build3 = CDLLNode(9)
        build4 = CDLLNode(1)
        build4.next = build3
        build3.next = build2
        build2.next = build1
        build1.next = build4
        build1.prev = build2
        build2.prev = build3
        build3.prev = build4
        build4.prev = build1

        hd = build4

        expected1 = CDLLNode(5)
        expected2 = CDLLNode(8)
        expected3 = CDLLNode(9)
        expected3.next = expected2
        expected2.next = expected1
        expected1.next = expected3
        expected1.prev = expected2
        expected2.prev = expected3
        expected3.prev = expected1

        expected = expected3

        test_list.head = hd

        test_list.delete(build4)

        self.assertEqual(test_list.head, expected)


    def test_delete_single(self):
        test_list = CDLL()

        build1 = CDLLNode(5)
        build1.next = build1
        build1.prev = build1

        hd = build1

        expected = None

        test_list.head = hd

        test_list.delete(build1)

        self.assertEqual(test_list.head, expected)

    def test_splice(self):
        build1 = CDLLNode(5)
        build2 = CDLLNode(8)
        build3 = CDLLNode(9)
        build4 = CDLLNode(1)
        build4.next = build3
        build3.next = build2
        build2.next = build1
        build1.next = build4
        build1.prev = build2
        build2.prev = build3
        build3.prev = build4
        build4.prev = build1

        buildl21 = CDLLNode(55)
        buildl22 = CDLLNode(88)
        buildl23 = CDLLNode(99)
        buildl24 = CDLLNode(11)
        buildl24.next = buildl23
        buildl23.next = buildl22
        buildl22.next = buildl21
        buildl21.next = buildl24
        buildl21.prev = buildl22
        buildl22.prev = buildl23
        buildl23.prev = buildl24
        buildl24.prev = buildl21


        expected1 = CDLLNode(1)
        expected2 = CDLLNode(9)
        expected3 = CDLLNode(8)
        expected4 = CDLLNode(5)
        expected5 = CDLLNode(11)
        expected6 = CDLLNode(99)
        expected7 = CDLLNode(88)
        expected8 = CDLLNode(55)

        expected1.next = expected2
        expected2.next = expected3
        expected3.next = expected4
        expected4.next = expected5
        expected5.next = expected6
        expected6.next = expected7
        expected7.next = expected8
        expected8.next = expected1

        expected1.prev = expected8
        expected2.prev = expected1
        expected3.prev = expected2
        expected4.prev = expected3
        expected5.prev = expected4
        expected6.prev = expected5
        expected7.prev = expected6
        expected8.prev = expected7

        expected = expected1

        test_list = CDLL()
        test_list.head = build4
        test_list2 = CDLL()
        test_list2.head = buildl24

        test_list.splice(test_list2)

        self.assertEqual(test_list.head, expected)
        self.assertEqual(test_list2.head, None)



if __name__ == '__main__':
    unittest.main()
