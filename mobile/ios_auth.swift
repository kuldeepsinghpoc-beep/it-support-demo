//
//  AuthViewController.swift
//  Mobile App - FIXED: Proper optional handling
//

import UIKit

class AuthViewController: UIViewController {
    
    func loginUser(email: String, password: String) {
        let url = URL(string: "https://api.production.com/auth/login")!
        var request = URLRequest(url: url)
        request.httpMethod = "POST"
        request.setValue("application/json", forHTTPHeaderField: "Content-Type")
        
        let body = ["email": email, "password": password]
        request.httpBody = try? JSONSerialization.data(withJSONObject: body)
        
        URLSession.shared.dataTask(with: request) { data, response, error in
            // FIXED: Proper error handling instead of force unwrapping
            guard let data = data, error == nil else {
                DispatchQueue.main.async {
                    self.showError("Network error. Please check your connection.")
                }
                return
            }
            
            // FIXED: Safe JSON parsing with optional binding
            if let json = try? JSONSerialization.jsonObject(with: data) as? [String: Any] {
                
                // FIXED: Check for user field existence before accessing
                if let user = json["user"] as? [String: Any],
                   let token = json["token"] as? String {
                    // Success path - user and token exist
                    DispatchQueue.main.async {
                        self.handleLoginSuccess(user: user, token: token)
                    }
                } else if let errorMessage = json["error"] as? String {
                    // API returned error response
                    DispatchQueue.main.async {
                        self.showError("Login failed: \(errorMessage)")
                    }
                } else {
                    // Unknown response format
                    DispatchQueue.main.async {
                        self.showError("Unexpected server response. Please try again.")
                    }
                }
            } else {
                // JSON parsing failed
                DispatchQueue.main.async {
                    self.showError("Invalid server response. Please try again.")
                }
            }
        }.resume()
    }
    
    // FIXED: Added helper methods for better UX
    private func handleLoginSuccess(user: [String: Any], token: String) {
        // Save token and navigate to main screen
        UserDefaults.standard.set(token, forKey: "auth_token")
        print("✅ Login successful for user: \(user["email"] ?? "unknown")")
        // Navigate to main screen...
    }
    
    private func showError(_ message: String) {
        let alert = UIAlertController(title: "Error", message: message, preferredStyle: .alert)
        alert.addAction(UIAlertAction(title: "OK", style: .default))
        self.present(alert, animated: true)
        print("⚠️  Login error: \(message)")
    }
}
