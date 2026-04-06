import React, { useState } from 'react'
import {
  Box,
  TextField,
  Button,
  Alert,
  Paper,
  Typography,
  Stack,
} from '@mui/material'
import { createCampaign } from '../api/campaigns.js'

const initialForm = { name: '', budget: '', spend: '' }

function CampaignForm({ onCampaignAdded }) {
  const [form, setForm] = useState(initialForm)
  const [errors, setErrors] = useState({})
  const [apiError, setApiError] = useState('')
  const [submitting, setSubmitting] = useState(false)

  const validate = () => {
    const newErrors = {}
    if (!form.name.trim()) {
      newErrors.name = 'Name is required.'
    }
    const budget = parseFloat(form.budget)
    if (form.budget === '' || isNaN(budget)) {
      newErrors.budget = 'Budget is required.'
    } else if (budget <= 0) {
      newErrors.budget = 'Budget must be greater than 0.'
    }
    const spend = parseFloat(form.spend)
    if (form.spend === '' || isNaN(spend)) {
      newErrors.spend = 'Spend is required.'
    } else if (spend < 0) {
      newErrors.spend = 'Spend must be 0 or greater.'
    }
    return newErrors
  }

  const handleChange = (e) => {
    const { name, value } = e.target
    setForm((prev) => ({ ...prev, [name]: value }))
    setErrors((prev) => ({ ...prev, [name]: '' }))
    setApiError('')
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    const validationErrors = validate()
    if (Object.keys(validationErrors).length > 0) {
      setErrors(validationErrors)
      return
    }

    setSubmitting(true)
    setApiError('')

    try {
      await createCampaign({
        name: form.name.trim(),
        budget: parseFloat(form.budget),
        spend: parseFloat(form.spend),
      })
      setForm(initialForm)
      setErrors({})
      onCampaignAdded()
    } catch (error) {
      if (error.response && error.response.data) {
        const data = error.response.data
        // Surface field-level errors from the API
        const fieldErrors = {}
        let generalError = ''
        Object.entries(data).forEach(([key, val]) => {
          const message = Array.isArray(val) ? val.join(' ') : String(val)
          if (['name', 'budget', 'spend'].includes(key)) {
            fieldErrors[key] = message
          } else {
            generalError += message + ' '
          }
        })
        if (Object.keys(fieldErrors).length > 0) {
          setErrors(fieldErrors)
        }
        if (generalError) {
          setApiError(generalError.trim())
        } else if (Object.keys(fieldErrors).length === 0) {
          setApiError('An unexpected error occurred. Please try again.')
        }
      } else {
        setApiError('Unable to connect to the server. Please try again.')
      }
    } finally {
      setSubmitting(false)
    }
  }

  return (
    <Paper sx={{ p: 3, mb: 2 }}>
      <Typography variant="h6" gutterBottom>
        Add Campaign
      </Typography>
      {apiError && (
        <Alert severity="error" sx={{ mb: 2 }}>
          {apiError}
        </Alert>
      )}
      <Box component="form" onSubmit={handleSubmit} noValidate>
        <Stack direction={{ xs: 'column', sm: 'row' }} spacing={2} alignItems="flex-start">
          <TextField
            label="Name"
            name="name"
            value={form.name}
            onChange={handleChange}
            error={Boolean(errors.name)}
            helperText={errors.name || ' '}
            required
            fullWidth
            size="small"
          />
          <TextField
            label="Budget (£)"
            name="budget"
            type="number"
            inputProps={{ min: 0.01, step: '0.01' }}
            value={form.budget}
            onChange={handleChange}
            error={Boolean(errors.budget)}
            helperText={errors.budget || ' '}
            required
            fullWidth
            size="small"
          />
          <TextField
            label="Spend (£)"
            name="spend"
            type="number"
            inputProps={{ min: 0, step: '0.01' }}
            value={form.spend}
            onChange={handleChange}
            error={Boolean(errors.spend)}
            helperText={errors.spend || ' '}
            required
            fullWidth
            size="small"
          />
          <Button
            type="submit"
            variant="contained"
            disabled={submitting}
            sx={{ minWidth: 160, mt: { xs: 0, sm: '4px' } }}
          >
            {submitting ? 'Adding...' : 'Add Campaign'}
          </Button>
        </Stack>
      </Box>
    </Paper>
  )
}

export default CampaignForm
