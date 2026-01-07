import axios from 'axios';

// create the instance of axios with the base uRL 
const api = axios.create({
    baseURL: 'http://localhost:8000'
});

// export the axios instance 
export default api;