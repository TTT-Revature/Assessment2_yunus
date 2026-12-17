CREATE DATABASE helpdesk_db;
USE helpdesk_db;

-- Create tables
CREATE TABLE agents (
    agent_id INT PRIMARY KEY,
    name VARCHAR(50),
    team VARCHAR(20),
    manager_id INT,
    FOREIGN KEY (manager_id) REFERENCES agents(agent_id));

CREATE TABLE categories (
    category_id INT PRIMARY KEY,
    name VARCHAR(50),
    parent_id INT,
    FOREIGN KEY (parent_id) REFERENCES categories(category_id));

CREATE TABLE sla (
    priority ENUM('HIGH', 'MEDIUM', 'LOW') PRIMARY KEY,
    hours INT);

CREATE TABLE tickets (
    ticket_id INT PRIMARY KEY,
    raised_by VARCHAR(30),
    category_id INT,
    priority ENUM('HIGH', 'MEDIUM', 'LOW'),
    agent_id INT,
    opened_at DATETIME,
    resolved_at DATETIME,
    status ENUM('RESOLVED', 'IN_PROGRESS', 'OPEN'),
    FOREIGN KEY (category_id) REFERENCES categories(category_id),
    FOREIGN KEY (agent_id) REFERENCES agents(agent_id),
    CHECK (resolved_at IS NULL OR resolved_at > opened_at));

-- Insert values
INSERT INTO agents (agent_id, name, team, manager_id) VALUES
(1, 'Ramya', 'L2', NULL),
(2, 'Sanjay', 'L1', 1),
(3, 'Tara', 'L1', 1),
(4, 'Uday', 'L2', 1),
(5, 'Varun', 'L1', 4);

INSERT INTO categories (category_id, name, parent_id)VALUES
(1, 'IT', NULL),
(2, 'Hardware', 1),
(3, 'Software', 1),
(4, 'Laptop', 2),
(5, 'Printer', 2),
(6, 'Email', 3),
(7, 'VPN', 3);

INSERT INTO sla (priority, hours) VALUES
('HIGH', 4),
('MEDIUM', 24),
('LOW', 48);

INSERT INTO tickets (ticket_id, raised_by, category_id, priority, agent_id, opened_at, resolved_at, status) VALUES
(101, 'emp_211', 4, 'HIGH', 2, '2026-12-01 09:10', '2026-12-01 12:40', 'RESOLVED'),
(102, 'emp_305', 6, 'LOW', 3, '2026-12-01 11:00', '2026-12-03 10:00', 'RESOLVED'),
(103, 'emp_118', 7, 'HIGH', 4, '2026-12-02 08:30', '2026-12-02 17:45', 'RESOLVED'),
(104, 'emp_211', 5, 'MEDIUM', 2, '2026-12-03 14:00', NULL, 'IN_PROGRESS'),
(105, 'emp_402', 7, 'HIGH', 5, '2026-12-04 10:15', '2026-12-04 11:05', 'RESOLVED'),
(106, 'emp_118', 4, 'MEDIUM', NULL, '2026-12-05 16:20', NULL, 'OPEN'),
(107, 'emp_377', 6, 'LOW', 3, '2026-12-08 09:00', '2026-12-08 09:40', 'RESOLVED'),
(108, 'emp_211', 4, 'HIGH', 2, '2026-12-09 10:00', '2026-12-09 18:30', 'RESOLVED');

