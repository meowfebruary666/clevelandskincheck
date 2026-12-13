import unittest
from datetime import datetime, timezone
from playwright.sync_api import sync_playwright
from server import parse_shop

class ShopTests(unittest.TestCase):
    def test_active_bundle_and_expired_offer(self):
        now = datetime.now(timezone.utc)
        data = {'date':now.isoformat(), 'entries':[
            {'brItems':[{'id':'other'},{'id':'Character_LiverRomaine'}]},
            {'outDate':now.isoformat(),'brItems':[{'id':'Character_HedgeSprig'}]}
        ]}
        result = parse_shop({'data':data}, now)
        self.assertTrue(result['available']['cleveland'])
        self.assertFalse(result['available']['hank'])
        data['date'] = '2000-01-01'
        with self.assertRaises(ValueError):
            parse_shop({'data':data}, now)

    def test_packaged_ui(self):
        with sync_playwright() as pw:
            browser = pw.chromium.launch(executable_path='/usr/bin/chromium')
            page = browser.new_page(reduced_motion='reduce')
            page.route('https://appassets.androidplatform.net/', lambda route:
                       route.fulfill(path='build/web/index.html',content_type='text/html'))
            data = {'date':datetime.now(timezone.utc).isoformat(),
                    'entries':[{'brItems':[{'id':'Character_CyclopsPrey'}]}]}
            page.route('https://fortnite-api.com/v2/shop', lambda route:
                       route.fulfill(json={'data':data},headers={'Access-Control-Allow-Origin':'*'}))
            page.goto('https://appassets.androidplatform.net/')
            page.wait_for_selector('#similar')
            self.assertEqual(page.inner_text('h1'),'not available')
            page.locator('.row').first.click()
            self.assertIn('in the shop!',page.inner_text('dialog'))
            page.click('#close')
            data['entries'][0]['brItems'].append({'id':'Character_LiverRomaine'})
            page.click('#refresh')
            page.wait_for_selector('.found')
            self.assertEqual(page.inner_text('h1'),'in the shop!')
            data['date'] = '2000-01-01'
            page.click('#refresh')
            page.wait_for_selector('.error')
            self.assertEqual(page.inner_text('h1'),'can’t check')
            browser.close()
