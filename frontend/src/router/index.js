import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import LoginView from '../views/LoginView.vue'
import AdminDashboard from '../views/AdminDashboard.vue'
import ExecutiveDashboard from '../views/ExecutiveDashboard.vue'
import ManagerResponder from '../views/ManagerResponder.vue'
import ManagerReviewer from '../views/ManagerReviewer.vue'

const router = createRouter({
    history: createWebHistory(import.meta.env.BASE_URL),
    routes: [
        {
            path: '/',
            redirect: to => {
                const auth = useAuthStore()
                if (!auth.isAuthenticated) return '/login'
                if (auth.userRole === 'Admin') return '/admin'
                if (auth.userRole === 'Executive') return '/executive'
                if (auth.userRole === 'Manager1') return '/manager1'
                if (auth.userRole === 'Manager2') return '/manager2'
                return '/login'
            }
        },
        {
            path: '/login',
            name: 'login',
            component: LoginView
        },
        {
            path: '/admin',
            name: 'admin',
            component: AdminDashboard,
            meta: { requiresAuth: true, role: 'Admin' }
        },
        {
            path: '/executive',
            name: 'executive',
            component: ExecutiveDashboard,
            meta: { requiresAuth: true, role: 'Executive' }
        },
        {
            path: '/manager1',
            name: 'manager1',
            component: ManagerResponder,
            meta: { requiresAuth: true, role: 'Manager1' }
        },
        {
            path: '/manager2',
            name: 'manager2',
            component: ManagerReviewer,
            meta: { requiresAuth: true, role: 'Manager2' }
        }
    ]
})

router.beforeEach((to, from, next) => {
    const auth = useAuthStore()
    if (to.meta.requiresAuth && !auth.isAuthenticated) {
        next('/login')
    } else if (to.meta.role && auth.userRole !== to.meta.role) {
        next('/') // Redirect to their dashboard
    } else {
        next()
    }
})

export default router
