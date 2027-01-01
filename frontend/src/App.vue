<script setup lang="ts">
</script>

<template>
  <el-container style="padding: 24px; display: flex;">
    <el-div style="width: 100%;">
      <el-menu router mode="horizontal" :ellipsis="false">
        <el-menu-item index="/">Home</el-menu-item>
        <el-menu-item index="/catalog">Catalog</el-menu-item>
        <el-menu-item index="/calculator">Calculator</el-menu-item>
        <el-menu-item index="/setting">Setting</el-menu-item>
      </el-menu>
      <el-main>
        <router-view />
      </el-main>
    </el-div>
  </el-container>
</template>
