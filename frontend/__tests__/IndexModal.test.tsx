import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import IndexModal from '../components/IndexModal';

global.fetch = jest.fn();

describe('IndexModal', () => {
  const mockOnClose = jest.fn();

  beforeEach(() => {
    jest.clearAllMocks();
  });

  it('does not render when isOpen is false', () => {
    const { container } = render(<IndexModal isOpen={false} onClose={mockOnClose} />);
    expect(container).toBeEmptyDOMElement();
  });

  it('renders when isOpen is true', () => {
    render(<IndexModal isOpen={true} onClose={mockOnClose} />);
    expect(screen.getByText('Index Document')).toBeInTheDocument();
  });

  it('shows error when non-pdf file is selected', async () => {
    render(<IndexModal isOpen={true} onClose={mockOnClose} />);
    
    const fileInput = document.querySelector('input[type="file"]') as HTMLInputElement;
    const file = new File(['hello'], 'hello.png', { type: 'image/png' });
    
    fireEvent.change(fileInput, { target: { files: [file] } });
    
    expect(await screen.findByText('Please select a valid PDF file.')).toBeInTheDocument();
  });

  it('shows success when pdf file is indexed successfully', async () => {
    (global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: async () => ({ status: 'success', chunks: 42 })
    });

    render(<IndexModal isOpen={true} onClose={mockOnClose} />);
    
    const fileInput = document.querySelector('input[type="file"]') as HTMLInputElement;
    const file = new File(['dummy pdf content'], 'test.pdf', { type: 'application/pdf' });
    
    fireEvent.change(fileInput, { target: { files: [file] } });
    
    expect(screen.getByText('test.pdf')).toBeInTheDocument();
    
    const startButton = screen.getByText('Start Indexing');
    expect(startButton).not.toBeDisabled();
    
    fireEvent.click(startButton);
    
    expect(await screen.findByText('Indexing your document...')).toBeInTheDocument();
    expect(await screen.findByText('Done! 42 chunks indexed successfully.')).toBeInTheDocument();
  });
});
