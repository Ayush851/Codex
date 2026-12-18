import os
import tempfile
import unittest
from datetime import date, timedelta

folder = tempfile.TemporaryDirectory()
os.environ['MED_DB'] = folder.name + '/test.db'
from app import app


class Demo(unittest.TestCase):
    def test_booking(self):
        def client():
            c = app.test_client()
            self.assertEqual(c.get('/').status_code,200)
            with c.session_transaction() as s:
                return c,s['csrf']
        a,x = client()
        b,y = client()
        payload = dict(item='Eye care',slot=f'{date.today()+timedelta(days=1)} · 10:00')
        self.assertEqual(a.post('/',data=payload).status_code,403)
        a.post('/',data=dict(payload,csrf=x))
        self.assertIn(b'time is taken',b.post('/',data=dict(payload,csrf=y),follow_redirects=True).data)
        b.post('/',data=dict(cancel=1,csrf=y))
        self.assertIn(b'My requests (1)',a.get('/').data)
        a.post('/',data=dict(cancel=1,csrf=x))
        self.assertIn(b'My requests (0)',a.get('/').data)
        self.assertIn(b'1 pack',a.post('/',data=dict(item='Demo medicine A',csrf=x),follow_redirects=True).data)
