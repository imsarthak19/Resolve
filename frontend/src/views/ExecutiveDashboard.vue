<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { useAuthStore } from '../stores/auth'
import { useRouter } from 'vue-router'

const tickets = ref([])
const newQuestion = ref('')
const filterStatus = ref('All')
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

const raiseTicket = async () => {
    if (!newQuestion.value) return
    try {
        await axios.post('http://localhost:5000/tickets', { question: newQuestion.value })
        message.value = 'Ticket raised successfully'
        newQuestion.value = ''
        fetchTickets()
    } catch (e) {
        message.value = 'Error raising ticket'
    }
}

const logout = () => {
    auth.logout()
    router.push('/login')
}

import { computed } from 'vue'

const filteredTickets = computed(() => {
    if (filterStatus.value === 'All') return tickets.value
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
                    <h1 class="text-xl font-bold text-gray-900">ResolveCore Executive</h1>
                </div>
                <div class="flex items-center space-x-4">
                    <span class="text-sm text-gray-500">Executive: {{ auth.user?.email }}</span>
                    <button @click="logout" class="text-sm hover:text-amber-600">Logout</button>
                </div>
            </div>
        </div>
    </nav>

    <main class="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        <!-- Raise Ticket Section -->
        <div class="bg-white shadow sm:rounded-lg mb-8 p-6">
            <h3 class="text-lg leading-6 font-medium text-gray-900 mb-4">Raise a New Ticket</h3>
            <form @submit.prevent="raiseTicket" class="space-y-4">
                <div>
                    <label class="block text-sm font-medium text-gray-700">Question</label>
                    <textarea v-model="newQuestion" rows="3" required class="mt-1 block w-full border-gray-300 rounded-md shadow-sm focus:ring-amber-500 focus:border-amber-500 sm:text-sm border p-2" placeholder="What is the process for..."></textarea>
                </div>
                <button type="submit" class="bg-amber-500 text-white px-6 py-2 rounded-md hover:bg-amber-600 transition font-medium shadow-sm">
                    Raise Ticket
                </button>
            </form>
             <p v-if="message" class="mt-2 text-sm text-green-600">{{ message }}</p>
        </div>

        <!-- My Tickets -->
        <div class="bg-white shadow overflow-hidden sm:rounded-lg">
            <div class="px-4 py-5 sm:px-6 flex justify-between items-center">
                <h3 class="text-lg leading-6 font-medium text-gray-900">My Tickets</h3>
                <div class="flex items-center space-x-2">
                    <label class="text-sm font-medium text-gray-700">Filter:</label>
                    <select v-model="filterStatus" class="rounded-md border-gray-300 shadow-sm focus:border-amber-500 focus:ring-amber-500 sm:text-sm border p-1">
                        <option>All</option>
                        <option>Answered</option>
                        <option>Reviewed</option>
                    </select>
                </div>
            </div>
            <div class="border-t border-gray-200">
                <ul class="divide-y divide-gray-200">
                    <li v-for="ticket in filteredTickets" :key="ticket.id" class="px-4 py-4 sm:px-6 hover:bg-gray-50">
                        <div class="flex items-center justify-between">
                            <p class="text-sm font-medium text-slate-800 truncate w-3/4">{{ ticket.question }}</p>
                            <div class="ml-2 flex-shrink-0 flex">
                                <span class="px-2 inline-flex text-xs leading-5 font-semibold rounded-full" 
                                :class="{
                                    'bg-green-100 text-green-800': ticket.status === 'Resolved',
                                    'bg-yellow-100 text-yellow-800': ticket.status === 'Open',
                                    'bg-blue-100 text-blue-800': ticket.status === 'Answered',
                                    'bg-red-100 text-red-800': ticket.status === 'Needs Revision'
                                }">
                                    {{ ticket.status }}
                                </span>
                            </div>
                        </div>
                        <div class="mt-2 text-sm text-gray-500" v-if="ticket.answer">
                            <p class="mb-1"><strong>Answer:</strong> {{ ticket.answer }}</p>
                            <p class="text-xs text-gray-400">Answered by: {{ ticket.manager1?.email || 'Unknown' }}</p>
                        </div>
                        <div class="mt-2 text-sm text-gray-500" v-if="ticket.manager2">
                             <p class="text-xs text-gray-400">Reviewed by: {{ ticket.manager2?.email }}</p>
                        </div>

                        <div class="mt-2 sm:flex sm:justify-between items-end">
                            <div class="sm:flex">
                                <p class="flex items-center text-sm text-gray-500">
                                    ID: #{{ ticket.id }}
                                </p>
                            </div>
                            <div class="mt-2 flex flex-col items-end text-xs text-gray-500 sm:mt-0">
                                <p>Created: {{ formatDate(ticket.created_at) }}</p>
                                <p v-if="ticket.updated_at !== ticket.created_at">Updated: {{ formatDate(ticket.updated_at) }}</p>
                            </div>
                        </div>
                    </li>
                </ul>
                <div v-if="tickets.length === 0" class="px-4 py-5 text-center text-gray-500 text-sm">
                    No tickets raised yet.
                </div>
            </div>
        </div>
    </main>
</div>
</template>
