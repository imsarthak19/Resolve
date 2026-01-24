<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { useAuthStore } from '../stores/auth'
import { useRouter } from 'vue-router'

const tickets = ref([])
const auth = useAuthStore()
const router = useRouter()
const activeTicketId = ref(null)
const answerText = ref('')

const fetchTickets = async () => {
    try {
        const response = await axios.get('http://localhost:5000/tickets')
        tickets.value = response.data
    } catch (e) {
        console.error(e)
    }
}

const openAnswerBox = (id, currentAnswer) => {
    activeTicketId.value = id
    answerText.value = currentAnswer || ''
}

const cancelAnswer = () => {
    activeTicketId.value = null
    answerText.value = ''
}

const submitAnswer = async (id) => {
    try {
        await axios.put(`http://localhost:5000/tickets/${id}/answer`, { answer: answerText.value })
        activeTicketId.value = null
        answerText.value = ''
        fetchTickets()
    } catch (e) {
        alert('Failed to submit answer')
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
                    <h1 class="text-xl font-bold text-gray-900">ResolveCore Responder</h1>
                </div>
                <div class="flex items-center space-x-4">
                    <span class="text-sm text-gray-500">Manager (Responder)</span>
                    <button @click="logout" class="text-sm text-gray-500 hover:text-amber-600">Logout</button>
                </div>
            </div>
        </div>
    </nav>

    <main class="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        <div class="bg-white shadow overflow-hidden sm:rounded-lg">
            <div class="px-4 py-5 sm:px-6">
                <h3 class="text-lg leading-6 font-medium text-gray-900">Pending Questions</h3>
                <p class="mt-1 max-w-2xl text-sm text-gray-500">Tickets awaiting your answer.</p>
            </div>
            <div class="border-t border-gray-200">
                <ul class="divide-y divide-gray-200">
                    <li v-for="ticket in tickets" :key="ticket.id" class="px-4 py-4 sm:px-6">
                        <div class="flex flex-col space-y-3">
                            <div class="flex justify-between">
                                <p class="text-sm font-semibold text-gray-900">Q: {{ ticket.question }}</p>
                                <span class="px-2 inline-flex text-xs leading-5 font-semibold rounded-full"
                                :class="{
                                     'bg-yellow-100 text-yellow-800': ticket.status === 'Open',
                                     'bg-red-100 text-red-800': ticket.status === 'Needs Revision'
                                }">
                                    {{ ticket.status }}
                                </span>
                            </div>
                            <p class="text-xs text-gray-500">Raised by Exec #{{ ticket.executive?.id }}</p>

                            <div v-if="ticket.status === 'Needs Revision'" class="bg-red-50 p-2 rounded text-sm text-red-700">
                                <strong>Reviewer Feedback:</strong> Needs Revision (Please update your answer)
                            </div>
                            
                            <!-- Answer Section -->
                            <div v-if="activeTicketId === ticket.id" class="mt-2">
                                <textarea v-model="answerText" rows="4" class="w-full border border-gray-300 rounded-md shadow-sm p-2 focus:ring-amber-500 focus:border-amber-500 sm:text-sm" placeholder="Type your answer here..."></textarea>
                                <div class="mt-2 flex space-x-2">
                                    <button @click="submitAnswer(ticket.id)" class="bg-amber-500 text-white px-3 py-1 rounded text-sm hover:bg-amber-600">Submit</button>
                                    <button @click="cancelAnswer" class="bg-gray-200 text-gray-700 px-3 py-1 rounded text-sm hover:bg-gray-300">Cancel</button>
                                </div>
                            </div>
                            <div v-else class="mt-2">
                                <p v-if="ticket.answer" class="text-sm text-gray-600 mb-2"><strong>Current Answer:</strong> {{ ticket.answer }}</p>
                                <button @click="openAnswerBox(ticket.id, ticket.answer)" class="text-slate-800 hover:text-amber-600 text-sm font-medium">
                                    {{ ticket.answer ? 'Edit Answer' : 'Write Answer' }}
                                </button>
                            </div>
                        </div>
                    </li>
                </ul>
                <div v-if="tickets.length === 0" class="px-4 py-5 text-center text-gray-500 text-sm">
                    No pending questions. Good job!
                </div>
            </div>
        </div>
    </main>
</div>
</template>
