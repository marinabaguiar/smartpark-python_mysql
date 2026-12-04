CREATE DATABASE IF NOT EXISTS smartpark;
USE smartpark;

CREATE TABLE IF NOT EXISTS movimentacoes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome_veiculo VARCHAR(50) NOT NULL,
    placa VARCHAR(7) NOT NULL,
    data_entrada DATETIME DEFAULT CURRENT_TIMESTAMP,
    data_saida DATETIME NULL,
    horas INT NULL,
    valor DECIMAL(10,2) NULL
);