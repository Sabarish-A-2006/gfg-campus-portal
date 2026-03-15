from app import app

with app.test_client() as c:
    # Log in as admin
    resp = c.post('/login', data={'email': 'admin@gfgcampus.com', 'password': 'admin123'}, follow_redirects=True)
    print('Login status:', resp.status_code)

    # Request dashboard
    resp = c.get('/admin/dashboard')
    print('Dashboard status:', resp.status_code)
    html = resp.get_data(as_text=True)
    print('Dashboard HTML length:', len(html))

    if 'TypeError' in html or 'Traceback' in html:
        print('Dashboard contains error output')
    else:
        print('Dashboard rendered OK')
