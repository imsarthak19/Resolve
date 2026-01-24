<script setup>
import { RouterView } from 'vue-router'
import { useAuthStore } from './stores/auth'
import axios from 'axios'
import { onMounted } from 'vue'

const auth = useAuthStore()

onMounted(() => {
    if (auth.token) {
        axios.defaults.headers.common['Authorization'] = `Bearer ${auth.token}`
    }
})
</script>

<template>
  <RouterView />
</template>
