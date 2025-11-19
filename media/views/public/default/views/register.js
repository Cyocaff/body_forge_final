import { request } from "../../api/request";

async function verify_register_type(key){
    const type_of_register = await request('/register','GET',{'key':key})

    let form_fields = ''

    if (type_of_register == 'client'){
        form_fields += `
            <input type="text" name="name"
        `
    }
}

export default async function register(){

}