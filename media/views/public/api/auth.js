import { auth_url } from "../base/settings.js";
import { request } from "../api/request.js";
export async function valid_credentials(){
    let response = '';
        try{
            response = await request(auth_url,'GET');
            if (response.status == 'ok'){
                console.log('valid credentials.')
                return 'true';
            }
        }catch(error){
            console.log('an error has ocurred on auth: '+ error )
            let error_detail = (JSON.parse(error).detail);
            if (error_detail == 'Invalid token.'){
                localStorage.removeItem('accessToken');
                return false;
            }
            if (error_detail == 'Authentication credentials were not provided.'){
                return false;
            }
            else{
                alert('error: connection with the backend server failed.');
                return false;
            }
        }
    }
