<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { useAuthStore } from '../stores/auth'
import { useRouter } from 'vue-router'

const tickets = ref([])
const newUser = ref({ email: '', password: '', role: 'Executive' })
const auth = useAuthStore()
const router = useRouter()
const message = ref('')

const fetchTickets = async () => {
    try {
        const response = await axios.get('http://localhost:5000/tickets')
        tickets.value = response.data
    } catch (e) {
        console.error(e)
    }
}

const createUser = async () => {
    try {
        await axios.post('http://localhost:5000/admin/users', newUser.value)
        message.value = 'User created successfully'
        newUser.value = { email: '', password: '', role: 'Executive' }
    } catch (e) {
        message.value = 'Error creating user'
    }
}

const logout = () => {
    auth.logout()
    router.push('/login')
}

onMounted(fetchTickets)
</script>

<template>
<div class="min-h-screen bg-gray-100">
    <nav class="bg-amazon-light text-white shadow">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex justify-between h-16">
                <div class="flex items-center">
                    <h1 class="text-xl font-bold">ResolveCore Admin</h1>
                </div>
                <div class="flex items-center">
                    <button @click="logout" class="text-sm hover:text-amazon-orange">Logout</button>
                </div>
            </div>
        </div>
    </nav>

    <main class="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        <!-- User Creation -->
        <div class="bg-white shadow sm:rounded-lg mb-8 p-6">
            <h3 class="text-lg leading-6 font-medium text-gray-900 mb-4">Create New User</h3>
            <form @submit.prevent="createUser" class="grid grid-cols-1 gap-y-6 sm:grid-cols-4 sm:gap-x-4 items-end">
                <div>
                    <label class="block text-sm font-medium text-gray-700">Email</label>
                    <input v-model="newUser.email" type="email" required class="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-amazon-orange focus:border-amazon-orange sm:text-sm border p-2">
                </div>
                <div>
                   <label class="block text-sm font-medium text-gray-700">Password</label>
                   <input v-model="newUser.password" type="password" required class="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-amazon-orange focus:border-amazon-orange sm:text-sm border p-2">
                </div>
                <div>
                   <label class="block text-sm font-medium text-gray-700">Role</label>
                   <select v-model="newUser.role" class="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-amazon-orange focus:border-amazon-orange sm:text-sm border p-2">
                       <option>Admin</option>
                       <option>Executive</option>
                       <option>Manager1</option>
                       <option>Manager2</option>
                   </select>
                </div>
                <button type="submit" class="bg-amazon-light text-white px-4 py-2 rounded-md hover:bg-amazon-dark transition">Create</button>
            </form>
             <p v-if="message" class="mt-2 text-sm text-green-600">{{ message }}</p>
        </div>

        <!-- Global Tickets Table -->
        <div class="bg-white shadow overflow-hidden sm:rounded-lg">
            <div class="px-4 py-5 sm:px-6">
                <h3 class="text-lg leading-6 font-medium text-gray-900">All Ticket Activity</h3>
            </div>
            <div class="border-t border-gray-200">
                <table class="min-w-full divide-y divide-gray-200">
                    <thead class="bg-gray-50">
                        <tr>
                            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">ID</th>
                            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Executive</th>
                            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Question</th>
                            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Status</th>
                            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Answer</th>
                            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Review</th>
                        </tr>
                    </thead>
                    <tbody class="bg-white divide-y divide-gray-200">
                        <tr v-for="ticket in tickets" :key="ticket.id">
                            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{{ ticket.id }}</td>
                            <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">{{ ticket.executive?.email }}</td>
                            <td class="px-6 py-4 text-sm text-gray-500 truncate max-w-xs">{{ ticket.question }}</td>
                            <td class="px-6 py-4 whitespace-nowrap">
                                <span class="px-2 inline-flex text-xs leading-5 font-semibold rounded-full" 
                                :class="{
                                    'bg-green-100 text-green-800': ticket.status === 'Resolved',
                                    'bg-yellow-100 text-yellow-800': ticket.status === 'Open',
                                    'bg-blue-100 text-blue-800': ticket.status === 'Answered',
                                    'bg-red-100 text-red-800': ticket.status === 'Needs Revision'
                                }">
                                    {{ ticket.status }}
                                </span>
                            </td>
                            <td class="px-6 py-4 text-sm text-gray-500 truncate max-w-xs">{{ ticket.answer || '-' }}</td>
                            <td class="px-6 py-4 text-sm text-gray-500">{{ ticket.review_status }}</td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
    </main>
</div>
</template>
