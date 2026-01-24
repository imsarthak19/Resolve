<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { useAuthStore } from '../stores/auth'
import { useRouter } from 'vue-router'

const tickets = ref([])
const filterStatus = ref('All')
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

import { computed } from 'vue'

const filteredTickets = computed(() => {
    if (filterStatus.value === 'All') return tickets.value
    if (filterStatus.value === 'Raised') return tickets.value.filter(t => t.status === 'Open')
    if (filterStatus.value === 'Answered') return tickets.value.filter(t => t.status === 'Answered')
    if (filterStatus.value === 'Reviewed') return tickets.value.filter(t => ['Resolved', 'Needs Revision'].includes(t.status))
    return tickets.value
})

const formatDate = (dateString) => {
    if (!dateString) return '-'
    return new Date(dateString).toLocaleString('en-IN', { 
        year: 'numeric', month: 'short', day: 'numeric', 
        hour: '2-digit', minute: '2-digit' 
    })
}

onMounted(fetchTickets)
</script>

<template>
<div class="min-h-screen bg-gray-100">
    <nav class="bg-white border-b border-gray-200">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex justify-between h-16">
                <div class="flex items-center">
                    <h1 class="text-xl font-bold text-gray-900">ResolveCore Admin</h1>
                </div>
                <div class="flex items-center space-x-4">
                     <span class="text-sm text-gray-500">Admin: {{ auth.user?.email }}</span>
                    <button @click="logout" class="text-sm text-gray-500 hover:text-gray-900">Logout</button>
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
                    <input v-model="newUser.email" type="email" required class="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-amber-500 focus:border-amber-500 sm:text-sm border p-2">
                </div>
                <div>
                   <label class="block text-sm font-medium text-gray-700">Password</label>
                   <input v-model="newUser.password" type="password" required class="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-amber-500 focus:border-amber-500 sm:text-sm border p-2">
                </div>
                <div>
                   <label class="block text-sm font-medium text-gray-700">Role</label>
                   <select v-model="newUser.role" class="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-amber-500 focus:border-amber-500 sm:text-sm border p-2">
                       <option>Admin</option>
                       <option>Executive</option>
                       <option>Manager1</option>
                       <option>Manager2</option>
                   </select>
                </div>
                <button type="submit" class="bg-slate-800 text-white px-4 py-2 rounded-md hover:bg-slate-900 transition">Create</button>
            </form>
             <p v-if="message" class="mt-2 text-sm text-green-600">{{ message }}</p>
        </div>

        <!-- Global Tickets Table -->
        <div class="bg-white shadow overflow-hidden sm:rounded-lg">
            <div class="px-4 py-5 sm:px-6 flex justify-between items-center">
                <h3 class="text-lg leading-6 font-medium text-gray-900">All Ticket Activity</h3>
                <div class="flex items-center space-x-2">
                    <label class="text-sm font-medium text-gray-700">Filter:</label>
                    <select v-model="filterStatus" class="rounded-md border-gray-300 shadow-sm focus:border-amber-500 focus:ring-amber-500 sm:text-sm border p-1">
                        <option>All</option>
                        <option>Raised</option>
                        <option>Answered</option>
                        <option>Reviewed</option>
                    </select>
                </div>
            </div>
            <div class="border-t border-gray-200">
                <table class="min-w-full divide-y divide-gray-200">
                    <thead class="bg-gray-50">
                        <tr>
                            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">ID</th>
                            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Raised By</th>
                            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Question</th>
                            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Status</th>
                            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Answered By</th>
                            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Reviewed By</th>
                            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Timeline</th>
                        </tr>
                    </thead>
                    <tbody class="bg-white divide-y divide-gray-200">
                        <tr v-for="ticket in filteredTickets" :key="ticket.id">
                            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{{ ticket.id }}</td>
                            <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">{{ ticket.executive?.email }}</td>
                            <td class="px-6 py-4 text-sm text-gray-500 truncate max-w-xs" :title="ticket.question">{{ ticket.question }}</td>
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
                            <td class="px-6 py-4 text-sm text-gray-500">{{ ticket.manager1?.email || '-' }}</td>
                            <td class="px-6 py-4 text-sm text-gray-500">{{ ticket.manager2?.email || '-' }}</td>
                             <td class="px-6 py-4 text-xs text-gray-500">
                                <div class="flex flex-col">
                                    <span>Created: {{ formatDate(ticket.created_at) }}</span>
                                    <span v-if="ticket.updated_at !== ticket.created_at">Updated: {{ formatDate(ticket.updated_at) }}</span>
                                </div>
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
    </main>
</div>
</template>
