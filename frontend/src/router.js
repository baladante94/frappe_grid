import { createRouter, createWebHistory } from 'vue-router'
import Home from './pages/Home.vue'

const routes = [
	{
		path: '/',
		name: 'Home',
		component: Home,
	},
]

const router = createRouter({
	// 'frontend' matches the base path usually used in Frappe apps
	history: createWebHistory('/frontend'),
	routes,
})

export default router
