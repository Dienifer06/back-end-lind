import React, { useEffect, useState } from 'react';
import axios from 'axios';

const Imoveis = () => {
  const [usuarios, setImoveis] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    axios.get('http://localhost:8000/sl/usuarios') 
      .then(response => {
        setUsuarios(response.data);
        setLoading(false);
      })
      .catch(error => {
        console.error('Erro ao buscar usuários:', error);
        setLoading(false);
      });
  }, []);

  if (loading) {
    return <p>Carregando usuários...</p>;
  }

  return (
    <div style={{ padding: '20px' }}>
      <h2>Lista de Imoveis</h2>

      <table border="1" cellPadding="10" cellSpacing="0">
        <thead>
          <tr>
            <th>ID</th>
            <th>titulo</th>
            <th>tipo</th>
            <th>valor_aluguel</th>
            <th>status</th>

          </tr>
        </thead>
        <tbody>
          {imoveis.map(imoveis => (
            <tr key={imoveis.id}>
              <td>{usuario.id}</td>
              <td>{usuario.nome}</td>
              <td>{usuario.email}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default Usuarios;