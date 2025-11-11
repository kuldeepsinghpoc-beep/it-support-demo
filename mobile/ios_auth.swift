// iOS Authentication Manager
// Handles user login flow

import Foundation

class AuthenticationManager {
    
    func login(username: String, password: String) {
        let credentials = ["username": username, "password": password]
        
        // BUG: Force unwrapping without safety checks!
        // Crashes when JSONSerialization fails
        let jsonData = try! JSONSerialization.data(withJSONObject: credentials)
        
        var request = URLRequest(url: URL(string: "https://api.example.com/auth/login")!)
        request.httpMethod = "POST"
        request.httpBody = jsonData
        request.setValue("application/json", forHTTPHeaderField: "Content-Type")
        
        // BUG: Force unwrapping response data causes crash!
        // No error handling for network failures or invalid responses
        URLSession.shared.dataTask(with: request) { data, response, error in
            // ⚠️ CRASH HERE when server returns error
            let token = String(data: data!, encoding: .utf8)!
            self.saveToken(token)
        }.resume()
    }
    
    private func saveToken(_ token: String) {
        UserDefaults.standard.set(token, forKey: "authToken")
    }
}
