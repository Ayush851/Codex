import os
import unittest
os.environ['DATABASE_URL']='sqlite://'
from app import app


class Exchange(unittest.TestCase):
    def test_match_and_chat(self):
        def member(name,teach,learn):
            c=app.test_client()
            c.get('/')
            with c.session_transaction() as s:
                token=s['csrf']
            c.post('/',data=dict(action='signup',handle=name,password='example123',csrf=token))
            c.post('/',data=dict(action='save',teach=teach,learn=learn,csrf=token))
            return c,token
        a,x=member('alice','Python','SQL')
        b,y=member('bob','sql','python')
        c,z=member('cara','Java','C++')
        self.assertIn(b'Two-way match',a.get('/').data)
        self.assertEqual(a.post('/chat/2',data=dict(body='hi')).status_code,403)
        a.post('/chat/2',data=dict(body='hello <bob>',csrf=x))
        self.assertIn(b'hello &lt;bob&gt;',b.get('/chat/1').data)
        self.assertNotIn(b'hello &lt;bob&gt;',c.get('/chat/1').data)
        a.post('/',data=dict(action='logout',csrf=x))
        self.assertEqual(a.get('/chat/2').status_code,403)
