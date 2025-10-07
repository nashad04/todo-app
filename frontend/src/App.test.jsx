// App.test.jsx
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import '@testing-library/jest-dom';
import { describe, test, expect, beforeEach, vi } from 'vitest';
import axios from 'axios';
import App from './App';

// Mock axios
vi.mock('axios');

describe('Todo App', () => {
  const mockTasks = [
    { id: 1, title: 'Test Task 1', description: 'Description 1', completed: false },
    { id: 2, title: 'Test Task 2', description: 'Description 2', completed: false },
  ];

  beforeEach(() => {
    vi.clearAllMocks();
  });

  describe('Component Rendering', () => {
    test('renders app title', () => {
      axios.get.mockResolvedValue({ data: [] });
      render(<App />);
      expect(screen.getByText('My Todo App')).toBeInTheDocument();
    });

    test('renders add task form', () => {
      axios.get.mockResolvedValue({ data: [] });
      render(<App />);
      expect(screen.getByPlaceholderText('task title')).toBeInTheDocument();
      expect(screen.getByPlaceholderText('task description')).toBeInTheDocument();
      expect(screen.getByRole('button', { name: /add task/i })).toBeInTheDocument();
    });

    test('renders tasks list section', () => {
      axios.get.mockResolvedValue({ data: [] });
      render(<App />);
      expect(screen.getByText('Tasks (Latest 5)')).toBeInTheDocument();
    });
  });

  describe('Fetching Tasks', () => {
    test('displays loading state while fetching', () => {
      axios.get.mockImplementation(() => new Promise(() => {}));
      render(<App />);
      expect(screen.getByText('Loading')).toBeInTheDocument();
    });

    test('fetches and displays tasks on mount', async () => {
      axios.get.mockResolvedValue({ data: mockTasks });
      render(<App />);

      await waitFor(() => {
        expect(screen.getByText('Test Task 1')).toBeInTheDocument();
        expect(screen.getByText('Description 1')).toBeInTheDocument();
        expect(screen.getByText('Test Task 2')).toBeInTheDocument();
      });
    });

    test('displays no tasks message when list is empty', async () => {
      axios.get.mockResolvedValue({ data: [] });
      render(<App />);

      await waitFor(() => {
        expect(screen.getByText('No tasks')).toBeInTheDocument();
      });
    });

    test('handles fetch error gracefully', async () => {
      const consoleError = vi.spyOn(console, 'error').mockImplementation(() => {});
      axios.get.mockRejectedValue(new Error('Network error'));
      
      render(<App />);

      await waitFor(() => {
        expect(consoleError).toHaveBeenCalled();
      });

      consoleError.mockRestore();
    });
  });

  describe('Creating Tasks', () => {
    test('creates new task with valid input', async () => {
      axios.get.mockResolvedValue({ data: [] });
      axios.post.mockResolvedValue({ data: { id: 3, title: 'New Task', description: 'New Desc' } });
      
      render(<App />);

      const titleInput = screen.getByPlaceholderText('task title');
      const descInput = screen.getByPlaceholderText('task description');
      const submitBtn = screen.getByRole('button', { name: /add task/i });

      fireEvent.change(titleInput, { target: { value: 'New Task' } });
      fireEvent.change(descInput, { target: { value: 'New Desc' } });
      fireEvent.click(submitBtn);

      await waitFor(() => {
        expect(axios.post).toHaveBeenCalledWith('http://localhost:8000/api/tasks/', {
          title: 'New Task',
          description: 'New Desc'
        });
      });
    });

    test('clears form after successful submission', async () => {
      axios.get.mockResolvedValue({ data: [] });
      axios.post.mockResolvedValue({ data: {} });
      
      render(<App />);

      const titleInput = screen.getByPlaceholderText('task title');
      const descInput = screen.getByPlaceholderText('task description');
      const submitBtn = screen.getByRole('button', { name: /add task/i });

      fireEvent.change(titleInput, { target: { value: 'Test' } });
      fireEvent.change(descInput, { target: { value: 'Test Desc' } });
      fireEvent.click(submitBtn);

      await waitFor(() => {
        expect(titleInput.value).toBe('');
        expect(descInput.value).toBe('');
      });
    });

    test('refreshes task list after creating task', async () => {
      axios.get.mockResolvedValueOnce({ data: [] })
               .mockResolvedValueOnce({ data: mockTasks });
      axios.post.mockResolvedValue({ data: {} });
      
      render(<App />);

      const titleInput = screen.getByPlaceholderText('task title');
      const descInput = screen.getByPlaceholderText('task description');
      const submitBtn = screen.getByRole('button', { name: /add task/i });

      fireEvent.change(titleInput, { target: { value: 'New Task' } });
      fireEvent.change(descInput, { target: { value: 'New Desc' } });
      fireEvent.click(submitBtn);

      await waitFor(() => {
        expect(axios.get).toHaveBeenCalledTimes(2);
      });
    });

    test('handles create error', async () => {
      const consoleError = vi.spyOn(console, 'error').mockImplementation(() => {});
      axios.get.mockResolvedValue({ data: [] });
      axios.post.mockRejectedValue(new Error('Create failed'));
      
      render(<App />);

      await waitFor(() => {
        expect(screen.getByText('No tasks')).toBeInTheDocument();
      });

      const titleInput = screen.getByPlaceholderText('task title');
      const descInput = screen.getByPlaceholderText('task description');
      const submitBtn = screen.getByRole('button', { name: /add task/i });

      fireEvent.change(titleInput, { target: { value: 'Test' } });
      fireEvent.change(descInput, { target: { value: 'Test Description' } });
      fireEvent.click(submitBtn);

      await waitFor(() => {
        expect(consoleError).toHaveBeenCalled();
      }, { timeout: 3000 });

      consoleError.mockRestore();
    });
  });

  describe('Completing Tasks', () => {
    test('marks task as complete when done button clicked', async () => {
      axios.get.mockResolvedValue({ data: mockTasks });
      axios.patch.mockResolvedValue({ data: {} });
      
      render(<App />);

      await waitFor(() => {
        expect(screen.getByText('Test Task 1')).toBeInTheDocument();
      });

      const doneButtons = screen.getAllByRole('button', { name: /done/i });
      fireEvent.click(doneButtons[0]);

      await waitFor(() => {
        expect(axios.patch).toHaveBeenCalledWith('http://localhost:8000/api/tasks/1/complete/');
      });
    });

    test('refreshes task list after completing task', async () => {
      axios.get.mockResolvedValue({ data: mockTasks });
      axios.patch.mockResolvedValue({ data: {} });
      
      render(<App />);

      await waitFor(() => {
        expect(screen.getByText('Test Task 1')).toBeInTheDocument();
      });

      const doneButton = screen.getAllByRole('button', { name: /done/i })[0];
      fireEvent.click(doneButton);

      await waitFor(() => {
        expect(axios.get).toHaveBeenCalledTimes(2);
      });
    });

    test('handles complete error gracefully', async () => {
      const consoleError = vi.spyOn(console, 'error').mockImplementation(() => {});
      axios.get.mockResolvedValue({ data: mockTasks });
      axios.patch.mockRejectedValue(new Error('Complete failed'));
      
      render(<App />);

      await waitFor(() => {
        expect(screen.getByText('Test Task 1')).toBeInTheDocument();
      });

      const doneButton = screen.getAllByRole('button', { name: /done/i })[0];
      fireEvent.click(doneButton);

      await waitFor(() => {
        expect(consoleError).toHaveBeenCalled();
      });

      consoleError.mockRestore();
    });
  });

  describe('Task Display', () => {
    test('displays all task fields correctly', async () => {
      axios.get.mockResolvedValue({ data: mockTasks });
      render(<App />);

      await waitFor(() => {
        mockTasks.forEach(task => {
          expect(screen.getByText(task.title)).toBeInTheDocument();
          expect(screen.getByText(task.description)).toBeInTheDocument();
        });
      });
    });

    test('renders correct number of tasks', async () => {
      axios.get.mockResolvedValue({ data: mockTasks });
      render(<App />);

      await waitFor(() => {
        const doneButtons = screen.getAllByRole('button', { name: /done/i });
        expect(doneButtons).toHaveLength(mockTasks.length);
      });
    });
  });
});