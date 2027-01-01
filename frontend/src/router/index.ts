import { createRouter, createWebHashHistory } from 'vue-router'

export const router = createRouter({
    history: createWebHashHistory(),
    routes: [
        { path: '/', name: 'home', component: () => import('../views/HomeView.vue') },
        { path: '/catalog', name: 'catalog', component: () => import('../views/CatalogView.vue') },
        { path: '/calculator', name: 'calculator', component: () => import('../views/CalculatorView.vue') },
        { path: '/settings', name: 'settings', component: () => import('../views/SettingsView.vue') },
        { path: '/:pathMatch(.*)*', redirect: '/' },
    ]
})            