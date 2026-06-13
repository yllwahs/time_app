import unittest
import requests
import json
import time

class TestTimeEndpoint(unittest.TestCase):
    
    def setUp(self):
        self.base_url = "http://localhost:6543"
        # Запускаем приложение в фоне (для CI/CD)
    
    def test_time_endpoint_returns_non_zero(self):
        """Проверяем, что роут /time возвращает ненулевое время"""
        response = requests.get(f"{self.base_url}/time")
        self.assertEqual(response.status_code, 200)
        
        data = response.json()
        self.assertIn("time", data)
        
        timestamp = data["time"]
        self.assertIsInstance(timestamp, int)
        self.assertGreater(timestamp, 0)
        
        # Проверяем, что время близко к текущему
        current_time = int(time.time())
        self.assertLess(abs(current_time - timestamp), 5)
    
    def test_time_endpoint_format(self):
        """Проверяем корректность формата JSON"""
        response = requests.get(f"{self.base_url}/time")
        data = response.json()
        
        self.assertEqual(len(data.keys()), 1)
        self.assertTrue("time" in data)

if __name__ == '__main__':
    unittest.main()
