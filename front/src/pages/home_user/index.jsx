import React, {useEffect} from "react"
import axios from "axios"



export default function HomeUser(){

    
    const token = localStorage.getItem('token')

    const listar = async ()=>{
        const response = await axios.get('http://127.0.0.1:8000/sl/usuarios/')
        console.log("listar usuraios", response.data)
    
    }
    
    useEffect(()=>{listar()},[])

    return(
        <div>
            <p>Página home User </p>
            
        </div>
    )

}






