import React from 'react'
import {
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  Chip,
  Typography,
} from '@mui/material'

const formatGBP = (value) =>
  Number(value).toLocaleString('en-GB', { style: 'currency', currency: 'GBP' })

const statusColor = (status) => {
  switch (status) {
    case 'OK':
      return 'success'
    case 'Warning':
      return 'warning'
    case 'Overspent':
      return 'error'
    default:
      return 'default'
  }
}

function CampaignTable({ campaigns }) {
  return (
    <TableContainer component={Paper} sx={{ mt: 3 }}>
      <Table>
        <TableHead>
          <TableRow>
            <TableCell><strong>Name</strong></TableCell>
            <TableCell align="right"><strong>Budget</strong></TableCell>
            <TableCell align="right"><strong>Spend</strong></TableCell>
            <TableCell align="center"><strong>Status</strong></TableCell>
          </TableRow>
        </TableHead>
        <TableBody>
          {campaigns.length === 0 ? (
            <TableRow>
              <TableCell colSpan={4} align="center">
                <Typography variant="body2" color="text.secondary">
                  No campaigns yet
                </Typography>
              </TableCell>
            </TableRow>
          ) : (
            campaigns.map((campaign) => (
              <TableRow key={campaign.id} hover>
                <TableCell>{campaign.name}</TableCell>
                <TableCell align="right">{formatGBP(campaign.budget)}</TableCell>
                <TableCell align="right">{formatGBP(campaign.spend)}</TableCell>
                <TableCell align="center">
                  <Chip
                    label={campaign.status}
                    color={statusColor(campaign.status)}
                    size="small"
                  />
                </TableCell>
              </TableRow>
            ))
          )}
        </TableBody>
      </Table>
    </TableContainer>
  )
}

export default CampaignTable
