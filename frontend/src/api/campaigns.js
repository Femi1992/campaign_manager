import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
})

export const getCampaigns = () => api.get('/campaigns/')

export const createCampaign = (data) => api.post('/campaigns/', data)
