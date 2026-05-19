<template>
  <div class="container">

    <h1>多 Agent 协同运营系统</h1>

    <el-input
      v-model="task"
      type="textarea"
      rows="6"
      placeholder="请输入运营任务"
    />

    <el-button
      type="primary"
      @click="submitTask"
    >
      执行任务
    </el-button>

    <el-card class="result">
      <pre>{{ result }}</pre>
    </el-card>

  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const task = ref('')
const result = ref('')

const submitTask = async () => {

  const res = await axios.post(
    'http://localhost:8000/task',
    {
      task: task.value
    }
  )

  result.value = JSON.stringify(res.data, null, 2)
}
</script>

<style>
.container {
  width: 800px;
  margin: 40px auto;
}

.result {
  margin-top: 20px;
}
</style>
