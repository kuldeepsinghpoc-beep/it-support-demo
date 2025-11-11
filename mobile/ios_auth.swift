import Foundation

class AuthenticationManager {
    func login(username: String, password: String) {
        let credentials = ["username": username, "password": password]
        
        // BUG: Force unwrapping optional without checking!
        let jsonData = try! JSONSerialization.data(withJSONObject: credentials)
        
        var request = URLRequest(url: URL(string: "https://api.example.com/auth/login")!)
        request.httpMethod = "POST"
        request.httpBody = jsonData
        request.setValue("application/json", forHTTPHeaderField: "Content-Type")
        
        // BUG: Assuming response is always valid - causes crash!
        URLSession.shared.dataTask(with: request) { data, response, error in
            let token = String(data: data!, encoding: .utf8)!  // CRASH HERE!
            self.saveToken(token)
        }.resume()
    }
}
