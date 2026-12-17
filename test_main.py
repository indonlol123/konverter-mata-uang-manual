import unittest
from main import konversi
class T(unittest.TestCase):
    def test_konversi(self):
        self.assertEqual(konversi(160000,16000),10); self.assertEqual(konversi(10,16000,True),160000)
if __name__=="__main__": unittest.main()
