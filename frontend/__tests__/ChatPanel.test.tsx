import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import ChatPanel from '../components/ChatPanel';

describe('ChatPanel', () => {
  it('renders correctly', () => {
    render(<ChatPanel />);
    expect(screen.getByPlaceholderText('Ask a question...')).toBeInTheDocument();
    expect(screen.getByText('Send')).toBeInTheDocument();
    expect(screen.getByText('Index documents')).toBeInTheDocument();
  });

  it('opens IndexModal when "Index documents" is clicked', () => {
    render(<ChatPanel />);
    const indexButton = screen.getByText('Index documents');
    fireEvent.click(indexButton);
    
    expect(screen.getByText('Index Document')).toBeInTheDocument();
    expect(screen.getByText(/Click or drag a PDF file here/)).toBeInTheDocument();
  });
});
