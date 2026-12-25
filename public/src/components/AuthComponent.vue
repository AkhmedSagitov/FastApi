

<template>
  <div>
    <h2>Register</h2>
    <form @submit.prevent="register">
      <div>
        <label for="registerName">Name</label>
        <input type="text" id="registerName" v-model="registerName">
      </div>
      <div>
        <label for="registerName">Age</label>
        <input type="text" id="registerAge" v-model="registerAge">
      </div>
      <button type="submit">Register</button>
    </form>

    <h2>Login</h2>
    <form @submit.prevent="login">
      <div>
        <label for="loginName">Name</label>
        <input type="text" id="loginName" v-model="loginName">
      </div>
      <button type="submit">Login</button>
    </form>
  </div>
</template>

<script>

  import axios from "axios";

  export default {
    name: 'AuthComponent',
    data() {
      return {
        registerName:'',
        registerAge: '',
        loginName: ''
      }
    },
    methods: {
     async register() {
        const response = await axios.post('http://127.0.0.1:8000/users/add', {
            name: this.registerName,
            age: this.registerAge
        })
       console.log(response)
       this.$emit('handleAuth')
      }
    }
  }
</script>
