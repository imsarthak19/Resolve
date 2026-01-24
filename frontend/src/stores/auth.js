import { defineStore } from 'pinia'
import axios from 'axios'

export const useAuthStore = defineStore('auth', {
    state: () => ({
        user: JSON.parse(localStorage.getItem('user')) || null,
        token: localStorage.getItem('token') || null,
    }),
    actions: {
        async login(email, password) {
            try {
                const response = await axios.post('http://localhost:5000/auth/login', {
                    email,
                    password
                })
                this.token = response.data.access_token
                this.user = response.data.user
                localStorage.setItem('token', this.token)
                localStorage.setItem('user', JSON.stringify(this.user))

                axios.defaults.headers.common['Authorization'] = `Bearer ${this.token}`
                return true
            } catch (error) {
                console.error('Login failed:', error)
                return false
            }
        },
        logout() {
            this.token = null
            this.user = null
            localStorage.removeItem('token')
            localStorage.removeItem('user')
            delete axios.defaults.headers.common['Authorization']
        }
    },
    getters: {
        isAuthenticated: (state) => !!state.token,
        userRole: (state) => state.user?.role
    }
})
