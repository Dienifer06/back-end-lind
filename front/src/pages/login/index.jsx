import React, {useState} from "react"
import {useNavigate} from 'react-router-dom' //navegar 
import axios from 'axios' //conversa com back 
import './styles.css' 

export default function Login(){ // exportando tudo isso que está na chave, conectrado no login  
    const [user, setUser] = useState('')
    const [password, setPassword] = useState('')
    const [message, setMessage] = useState('')

    const navigate = useNavigate()

    const logar = async ()=>{
        try {
            const response = await axios.post(
                'http://127.0.0.1:8000/sl/token',
                {
                    username: user,
                    password: password
                }
            )
            localStorage.setItem('token', response.data.access)
            setMessage("Usuário logado")
            navigate('/homeuser')
            
        } catch (error) {
            console.log("Error: ", error);
            setMessage("Usuário ou senha inválido...")
        }

    }

    return(
        <div className="container_login">
            <section className="section_1">
                <p className="user">Login</p>

                <p>Usuario</p>
                <input
                    className="caixa"
                    value={user}
                    onChange={(e)=>{setUser(e.target.value)}} //quando eu alterar o input, ele vai mandar o que estou dgitando 
                    placeholder="User"
                />

                <p>Senha</p>
                <input
                    className="caixa"
                    value={password}
                    onChange={(e)=>{setPassword(e.target.value)}} //e = evente - vai montar de acordo com o que eu digitar 
                    placeholder="Password"
                />

                <div className="text_1">
                    <p>{message}</p>
                </div>

                <button className="btn_1" onClick={logar}>Enter</button>
            </section>
        </div>
    )
}
