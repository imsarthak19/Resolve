<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { useAuthStore } from '../stores/auth'
import { useRouter } from 'vue-router'

const tickets = ref([])
const auth = useAuthStore()
const router = useRouter()

const fetchTickets = async () => {
    try {
        const response = await axios.get('http://localhost:5000/tickets')
        tickets.value = response.data
    } catch (e) {
        console.error(e)
    }
}

const reviewTicket = async (id, status) => {
    try {
        await axios.put(`http://localhost:5000/tickets/${id}/review`, { review_status: status })
        fetchTickets()
    } catch (e) {
        alert('Failed to submit review')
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
    <nav class="bg-white border-b border-gray-200">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex justify-between h-16">
                <div class="flex items-center">
                    <h1 class="text-xl font-bold text-gray-900">ResolveCore Reviewer</h1>
                </div>
                <div class="flex items-center space-x-4">
                    <span class="text-sm text-gray-500">Manager (Reviewer)</span>
                    <button @click="logout" class="text-sm hover:text-amber-600">Logout</button>
                </div>
            </div>
        </div>
    </nav>

    <main class="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        <div class="bg-white shadow overflow-hidden sm:rounded-lg">
            <div class="px-4 py-5 sm:px-6">
                <h3 class="text-lg leading-6 font-medium text-gray-900">Answers to Review</h3>
                <p class="mt-1 max-w-2xl text-sm text-gray-500">Approve answers to resolve tickets or request revisions.</p>
            </div>
            <div class="border-t border-gray-200">
                <ul class="divide-y divide-gray-200">
                    <li v-for="ticket in tickets" :key="ticket.id" class="px-4 py-4 sm:px-6">
                        <div class="flex flex-col space-y-4">
                            <div>
                                <p class="text-sm text-gray-500 mb-1">Question:</p>
                                <p class="text-base font-semibold text-gray-900">{{ ticket.question }}</p>
                            </div>
                            <div class="bg-blue-50 p-3 rounded-md border border-blue-100">
                                <p class="text-sm text-gray-500 mb-1">Proposed Answer:</p>
                                <p class="text-base text-gray-800">{{ ticket.answer }}</p>
                            </div>
                            
                            <div class="flex items-center justify-end space-x-3 mt-2" v-if="ticket.status === 'Answered'">
                                <button @click="reviewTicket(ticket.id, 'Needs Revision')" class="px-4 py-2 border border-red-300 text-red-700 rounded-md text-sm hover:bg-red-50 font-medium transition">
                                    Needs Revision
                                </button>
                                <button @click="reviewTicket(ticket.id, 'Approved')" class="px-4 py-2 bg-green-600 text-white rounded-md text-sm hover:bg-green-700 font-medium shadow-sm transition">
                                    Approve & Resolve
                                </button>
                            </div>
                            <div v-else class="flex justify-end">
                                 <span class="text-sm font-medium" :class="ticket.review_status === 'Approved' ? 'text-green-600' : 'text-gray-500'">
                                     Status: {{ ticket.review_status || 'Pending' }}
                                 </span>
                            </div>
                        </div>
                    </li>
                </ul>
                <div v-if="tickets.length === 0" class="px-4 py-5 text-center text-gray-500 text-sm">
                    No answers pending review.
                </div>
            </div>
        </div>
    </main>
</div>
</template>
