<script setup lang="ts">
  import { useRoute } from 'vue-router'
  // 当前路由，用于让侧边菜单高亮当前页面（:default-active）
  const route = useRoute()
</script>

<template>
  <el-container>
    <el-header height="84px">
      <h1>星临者工具箱</h1>
    </el-header>
    <el-container>
      <el-aside width="100px">
        <el-menu router mode="vertical" :default-active="route.path">
          <el-menu-item index="/">概览</el-menu-item>
          <el-menu-item index="/catalog">图鉴</el-menu-item>
          <el-menu-item index="/calculator">计算器</el-menu-item>
          <el-menu-item index="/settings">设置</el-menu-item>
        </el-menu>
      </el-aside>
      <el-main>
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>
