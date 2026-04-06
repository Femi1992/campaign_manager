import { useState, useEffect } from 'react'
import { Container, Typography, Box, Alert } from '@mui/material'
import CampaignForm from './components/CampaignForm.jsx'
import CampaignTable from './components/CampaignTable.jsx'
import { getCampaigns } from './api/campaigns.js'

function App() {
  const [campaigns, setCampaigns] = useState([])
  const [fetchError, setFetchError] = useState('')

  const fetchCampaigns = async () => {
    try {
      const response = await getCampaigns()
      setCampaigns(response.data)
      setFetchError('')
    } catch {
      setFetchError('Unable to load campaigns. Please check your connection and refresh.')
    }
  }

  useEffect(() => {
    fetchCampaigns()
  }, [])

  const handleCampaignAdded = () => {
    fetchCampaigns()
  }

  return (
    <Container maxWidth="lg">
      <Box sx={{ py: 4 }}>
        <Typography variant="h4" component="h1" gutterBottom>
          Campaign Budget Tracker
        </Typography>
        {fetchError && (
          <Alert severity="error" sx={{ mb: 2 }}>
            {fetchError}
          </Alert>
        )}
        <CampaignForm onCampaignAdded={handleCampaignAdded} />
        <CampaignTable campaigns={campaigns} />
      </Box>
    </Container>
  )
}

export default App
