import unittest

from solutions import amazon as a


def to_list(node):
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


def from_list(values):
    head = None
    for v in reversed(values):
        head = a.ListNode(v, head)
    return head


class HashingAndWindows(unittest.TestCase):
    def test_two_sum(self):
        self.assertEqual(a.two_sum([2, 7, 11, 15], 9), [0, 1])
        self.assertEqual(a.two_sum([3, 3], 6), [0, 1])

    def test_top_k_words(self):
        words = ["i", "love", "leetcode", "i", "love", "coding"]
        self.assertEqual(a.top_k_frequent_words(words, 2), ["i", "love"])

    def test_longest_substring(self):
        self.assertEqual(a.length_of_longest_substring("abcabcbb"), 3)
        self.assertEqual(a.length_of_longest_substring("abba"), 2)
        self.assertEqual(a.length_of_longest_substring(""), 0)

    def test_trap(self):
        self.assertEqual(a.trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6)
        self.assertEqual(a.trap([]), 0)


class Heaps(unittest.TestCase):
    def test_k_closest(self):
        self.assertEqual(sorted(a.k_closest([[3, 3], [5, -1], [-2, 4]], 2)), [[-2, 4], [3, 3]])

    def test_merge_k(self):
        lists = [from_list([1, 4, 5]), from_list([1, 3, 4]), from_list([2, 6]), None]
        self.assertEqual(to_list(a.merge_k_lists(lists)), [1, 1, 2, 3, 4, 4, 5, 6])


class Graphs(unittest.TestCase):
    def test_islands(self):
        grid = [list("11000"), list("11000"), list("00100"), list("00011")]
        self.assertEqual(a.num_islands(grid), 3)

    def test_oranges(self):
        self.assertEqual(a.oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]), 4)
        self.assertEqual(a.oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]), -1)
        self.assertEqual(a.oranges_rotting([[0, 2]]), 0)

    def test_ladder(self):
        words = ["hot", "dot", "dog", "lot", "log", "cog"]
        self.assertEqual(a.ladder_length("hit", "cog", words), 5)
        self.assertEqual(a.ladder_length("hit", "cog", words[:-1]), 0)

    def test_course_order(self):
        order = a.find_order(4, [[1, 0], [2, 0], [3, 1], [3, 2]])
        pos = {c: i for i, c in enumerate(order)}
        self.assertTrue(pos[0] < pos[1] < pos[3] and pos[2] < pos[3])
        self.assertEqual(a.find_order(2, [[0, 1], [1, 0]]), [])


class TreesAndDesign(unittest.TestCase):
    def test_codec_round_trip(self):
        root = a.TreeNode(1, a.TreeNode(2), a.TreeNode(3, a.TreeNode(4), a.TreeNode(5)))
        data = a.serialize(root)
        self.assertEqual(a.serialize(a.deserialize(data)), data)
        self.assertIsNone(a.deserialize(a.serialize(None)))

    def test_lru(self):
        c = a.LRUCache(2)
        c.put(1, 1)
        c.put(2, 2)
        self.assertEqual(c.get(1), 1)
        c.put(3, 3)
        self.assertEqual(c.get(2), -1)
        c.put(4, 4)
        self.assertEqual(c.get(1), -1)
        self.assertEqual(c.get(3), 3)

    def test_time_map(self):
        t = a.TimeMap()
        t.set("foo", "bar", 1)
        self.assertEqual(t.get("foo", 3), "bar")
        t.set("foo", "bar2", 4)
        self.assertEqual(t.get("foo", 4), "bar2")
        self.assertEqual(t.get("foo", 0), "")


class Misc(unittest.TestCase):
    def test_merge_intervals(self):
        self.assertEqual(a.merge_intervals([[8, 10], [1, 3], [2, 6], [15, 18]]), [[1, 6], [8, 10], [15, 18]])

    def test_parentheses(self):
        self.assertTrue(a.is_valid_parentheses("()[]{}"))
        self.assertFalse(a.is_valid_parentheses("(]"))
        self.assertFalse(a.is_valid_parentheses("(("))

    def test_word_break(self):
        self.assertTrue(a.word_break("applepenapple", ["apple", "pen"]))
        self.assertFalse(a.word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]))

    def test_coin_change(self):
        self.assertEqual(a.coin_change([1, 2, 5], 11), 3)
        self.assertEqual(a.coin_change([2], 3), -1)
        self.assertEqual(a.coin_change([1], 0), 0)


if __name__ == "__main__":
    unittest.main()
