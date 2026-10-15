import unittest
import os
import json
import io
import numpy as np
from app import app, init_db
from ml.link_analysis import analyze_link
from ml.text_analysis import analyze_text_message
from ml.data_processing.feature_extraction import extract_features

class VoiceDeepfakeDetectorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        os.makedirs('uploads', exist_ok=True)
        init_db()
        app.config['TESTING'] = True
        cls.client = app.test_client()

    def test_link_analysis_typosquatting(self):
        res = analyze_link("http://sbii.co.in")
        self.assertEqual(res["verdict"], "Red")
        self.assertIn("impersonating", res["reason"])

    def test_link_analysis_shortener(self):
        res = analyze_link("https://bit.ly/claim-prize")
        self.assertEqual(res["verdict"], "Amber")
        self.assertIn("shortened link", res["reason"])

    def test_link_analysis_suspicious_tld(self):
        res = analyze_link("http://secure-login.xyz")
        self.assertEqual(res["verdict"], "Red")
        self.assertIn("untrusted extension", res["reason"])

    def test_link_analysis_ip_address(self):
        res = analyze_link("http://192.168.1.1/login")
        self.assertEqual(res["verdict"], "Red")
        self.assertIn("IP numbers", res["reason"])

    def test_link_analysis_legit(self):
        res = analyze_link("https://sbi.co.in")
        self.assertEqual(res["verdict"], "Green")

    def test_text_analysis_utility_cutoff(self):
        res = analyze_text_message("Dear customer, your electricity power will be cut off tonight. Call immediately.")
        self.assertEqual(res["verdict"], "Red")
        self.assertEqual(res["category"], "utility_cutoff")

    def test_text_analysis_kyc_pan(self):
        res = analyze_text_message("Your SBI bank account suspended KYC expire update now: http://example.com")
        self.assertEqual(res["verdict"], "Red")
        self.assertEqual(res["category"], "kyc_pan")

    def test_text_analysis_safe(self):
        res = analyze_text_message("Hi mom, I will be home by 7 PM for dinner.")
        self.assertEqual(res["verdict"], "Green")

    def test_feature_extraction(self):
        sample_audio = os.path.join("sample_audio", "fake_sample.wav")
        if os.path.exists(sample_audio):
            features = extract_features(sample_audio)
            self.assertEqual(features.shape, (36,))
            self.assertTrue(np.all(np.isfinite(features)))

    def test_routes_get(self):
        for route in ['/', '/dashboard', '/about', '/history']:
            response = self.client.get(route)
            self.assertEqual(response.status_code, 200, f"Route {route} failed")

    def test_route_analyze_text(self):
        payload = {"text": "URGENT: Your electricity disconnects today unless you pay immediately."}
        response = self.client.post('/analyze_text', json=payload)
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data["verdict"], "Red")

    def test_route_analyze_link(self):
        payload = {"url": "https://hdfcbank.security-check.xyz"}
        response = self.client.post('/analyze_link', json=payload)
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data["verdict"], "Red")

    def test_route_analyze_audio(self):
        sample_audio = os.path.join("sample_audio", "fake_sample.wav")
        if os.path.exists(sample_audio):
            with open(sample_audio, 'rb') as f:
                audio_bytes = f.read()
            data = {
                'audio': (io.BytesIO(audio_bytes), 'fake_sample.wav')
            }
            response = self.client.post('/analyze', data=data, content_type='multipart/form-data')
            self.assertEqual(response.status_code, 200)
            json_data = response.get_json()
            self.assertIn('result', json_data)
            self.assertIn('confidence', json_data)
            self.assertIn('verdict', json_data)
            print("\nAudio Analysis Result:", json_data)

if __name__ == '__main__':
    unittest.main()
